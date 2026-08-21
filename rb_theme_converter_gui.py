#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Rockbox Theme Converter — GUI
Standalone single-file application. No separate engine file needed.

Requirements:
    pip install Pillow

Run:
    python  rb_theme_converter_gui.py          (Linux / macOS)
    pythonw rb_theme_converter_gui.py          (Windows — no console window)

Arch Linux note:
    sudo pacman -S tk      # install system tk package first
"""

# ══════════════════════════════════════════════════════════════════════════════
# CONVERTER ENGINE
# ══════════════════════════════════════════════════════════════════════════════

import re, sys, os, shutil, zipfile, struct, threading, tempfile, traceback, json
from pathlib import Path, PurePosixPath
from PIL import Image

DEFAULT_SRC      = (320, 240)
DEFAULT_DST      = (480, 360)
SKIN_EXTENSIONS  = {".wps", ".rwps", ".sbs", ".rsbs", ".fms", ".rfms"}
IMAGE_EXTENSIONS = {".bmp", ".png"}

# Default rockbox root prefix written into CFG paths.
# Can be overridden from the GUI Settings panel.
DEFAULT_ROCKBOX_PREFIX = "/sdcard"

# Icon threshold: images at or below this on either side use NEAREST resampling.
DEFAULT_ICON_MAX_PX = 32


# ── Scaling ───────────────────────────────────────────────────────────────────

def make_scaler(src_wh, dst_wh):
    sx = dst_wh[0] / src_wh[0]
    sy = dst_wh[1] / src_wh[1]
    def scale(val, axis):
        if val in (-1, 0):
            return val
        f = sx if axis == "x" else sy
        return -round(-val * f) if val < 0 else round(val * f)
    return scale, sx, sy


def scale_tag_coords(match, coord_groups, axes, scale_fn):
    original = match.group(0)
    base     = match.start()
    repls    = []
    for idx, axis in zip(coord_groups, axes):
        raw = match.group(idx)
        if raw is None:
            continue
        stripped = raw.strip()
        if stripped in ("-", "") or stripped.endswith("%"):
            continue
        try:
            num    = int(stripped)
            scaled = str(scale_fn(num, axis))
            s, e   = match.span(idx)
            repls.append((s - base, e - base, scaled))
        except ValueError:
            pass
    if not repls:
        return original
    result = list(original)
    for s, e, new in sorted(repls, key=lambda r: r[0], reverse=True):
        result[s:e] = list(new)
    return "".join(result)


def build_patterns(scale_fn):
    I  = r"(-?\d+|-)"
    NS = r"[^|,)]*"
    TR = r"(?:[|,][^)\n]*)*"
    patterns = []
    def add(pat, groups, axes):
        patterns.append((re.compile(pat), groups, axes, scale_fn))
    for sep, lp, rp in [(r",", r"\(", r"\)?"), (r"\|", r"\|", r"")]:
        S = sep
        for tag in ("V", "VB"):
            add(rf"(%{tag}{lp}{I}{S}{I}{S}{I}{S}{I}{TR}{rp})", [2,3,4,5], ["x","y","x","y"])
        for tag in ("Vl", "Vi"):
            add(rf"(%{tag}{lp}{NS}{S}{I}{S}{I}{S}{I}{S}{I}{TR}{rp})", [2,3,4,5], ["x","y","x","y"])
        add(rf"(%xl{lp}{NS}{S}{NS}{S}{I}{S}{I}(?:{S}\d+)?{TR}{rp})", [2,3], ["x","y"])
        add(rf"(%x{lp}{NS}{S}{NS}{S}{I}{S}{I}{TR}{rp})", [2,3], ["x","y"])
        add(rf"(%Cl{lp}{I}{S}{I}{S}{I}{S}{I}{TR}{rp})", [2,3,4,5], ["x","y","x","y"])
        for tag in ("pb", "pv", "bl", "pL", "pR"):
            add(rf"(%{tag}{lp}{I}{S}{I}{S}{I}{S}{I}{TR}{rp})", [2,3,4,5], ["x","y","x","y"])
        add(rf"(%T{lp}{I}{S}{I}{S}{I}{S}{I}{S}{NS}{TR}{rp})", [2,3,4,5], ["x","y","x","y"])
        add(rf"(%dr{lp}{I}{S}{I}{S}{I}{S}{I}(?:{S}{NS})?{rp})", [2,3,4,5], ["x","y","x","y"])
        for tag in ("e", "pm"):
            add(rf"(%{tag}{lp}{I}{S}{I}{S}{I}{S}{I}{rp})", [2,3,4,5], ["x","y","x","y"])
        add(rf"(%Lb{lp}{NS}{S}{I}{S}{I}{TR}{rp})", [2,3], ["x","y"])
    return patterns


def convert_skin_line(line, patterns):
    for pat, groups, axes, scale_fn in patterns:
        def replacer(m, _g=groups, _a=axes, _s=scale_fn):
            return scale_tag_coords(m, _g, _a, _s)
        line = pat.sub(replacer, line)
    return line


# ── Frame counts ──────────────────────────────────────────────────────────────

def extract_frame_counts(skin_dir):
    frame_counts = {}
    pat = re.compile(
        r"%xl[\|(][^|,)]+[|,]([^|,)]+)[|,]-?\d+[|,]-?\d+(?:[|,](\d+))?",
        re.IGNORECASE)
    for f in skin_dir.rglob("*"):
        if f.suffix.lower() not in SKIN_EXTENSIONS:
            continue
        try:
            text = f.read_text(encoding="utf-8", errors="replace")
        except Exception:
            continue
        for m in pat.finditer(text):
            fname = Path(m.group(1).strip()).name.lower()
            count = int(m.group(2)) if m.group(2) else 1
            frame_counts[fname] = max(frame_counts.get(fname, 1), count)
    return frame_counts


# ── Font remapping ────────────────────────────────────────────────────────────

def read_fnt_size(fnt_path):
    m = re.match(r'^(\d+)-', fnt_path.stem)
    if m:
        return int(m.group(1))
    try:
        with open(fnt_path, 'rb') as f:
            if f.read(4) == b'\x00\x00\x00\x00':
                f.seek(4)
                h = struct.unpack('<H', f.read(2))[0]
                return h if 4 < h < 200 else None
    except Exception:
        pass
    return None


def build_font_remap(src_font_dir, dst_font_dir, sy):
    if not dst_font_dir or not dst_font_dir.is_dir():
        return {}
    if not src_font_dir or not src_font_dir.is_dir():
        return {}
    dst_by_family = {}
    for fp in dst_font_dir.glob("*.fnt"):
        m = re.match(r'^(\d+)-(.+)$', fp.stem)
        if not m:
            continue
        dst_by_family.setdefault(m.group(2).lower(), {})[int(m.group(1))] = fp
    remap = {}
    for fp in src_font_dir.glob("*.fnt"):
        src_size = read_fnt_size(fp)
        if src_size is None:
            continue
        m = re.match(r'^(\d+)-(.+)$', fp.stem)
        if not m:
            continue
        family    = m.group(2).lower()
        target_sz = round(src_size * sy)
        if family not in dst_by_family:
            continue
        candidates = dst_by_family[family]
        best = candidates.get(target_sz) or min(
            candidates.values(),
            key=lambda p: abs((read_fnt_size(p) or 0) - target_sz))
        if best.name != fp.name:
            remap[fp.name.lower()] = best.name
    return remap


def apply_font_remap_to_skin(text, remap):
    if not remap:
        return text
    def repl_fl(m):
        new_fname = remap.get(m.group(2).strip().lower(), m.group(2).strip())
        return f"%Fl({m.group(1)},{new_fname})"
    return re.sub(r"%Fl\((\d+),([^)]+)\)", repl_fl, text)


# ── Config file ───────────────────────────────────────────────────────────────

REQUIRED_CFG_KEYS = [
    ('wps',              None),
    ('sbs',              '-'),
    ('fms',              '-'),
    ('font',             None),
    ('backdrop',         '-'),
    ('iconset',          '-'),
    ('viewers iconset',  '-'),
    ('show icons',       'off'),
    ('statusbar',        'off'),
    ('scrollbar',        'off'),
    ('ui viewport',      '-'),
    ('foreground color', 'FFFFFF'),
    ('background color', '000000'),
    ('selector type',    'bar (inverse)'),
    ('list padding',     '0'),
    ('filetype colours', '-'),
]


def fix_rockbox_path(val, rockbox_prefix):
    """
    Rewrite any /.rockbox/... path to <rockbox_prefix>/.rockbox/...
    Always uses forward-slash posix paths regardless of host OS,
    since these paths live inside the DAP (Linux filesystem).
    """
    v = val.strip()
    if not v or v == '-':
        return v
    target = rockbox_prefix.rstrip('/') + '/'
    if v.startswith(target + '.rockbox/'):
        return v
    m = re.search(r'(\.rockbox/.+)', v)
    return (target + m.group(1)) if m else v


def convert_cfg_file(src, dst, src_wh, dst_wh, font_remap, rockbox_prefix):
    try:
        text = src.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        text = src.read_text(encoding="latin-1")
    lines = text.splitlines()
    existing = {}
    for i, line in enumerate(lines):
        s = line.strip()
        if s.startswith('#') or ':' not in s:
            continue
        raw_key, _, raw_val = s.partition(':')
        key = raw_key.strip().lower()
        existing[key] = (raw_key.strip(), raw_val.split('#')[0].strip(), i)
    updated = {}
    for key, (orig_key, orig_val, _) in existing.items():
        new_val = orig_val
        if '/' in orig_val or 'rockbox' in orig_val.lower():
            new_val = fix_rockbox_path(orig_val, rockbox_prefix)
        new_val = re.sub(rf'\b{src_wh[0]}\b', str(dst_wh[0]), new_val)
        new_val = re.sub(rf'\b{src_wh[1]}\b', str(dst_wh[1]), new_val)
        if key == 'font' and new_val != '-':
            fname = Path(new_val).name.lower()
            if fname in font_remap:
                parent  = new_val.rsplit('/', 1)[0]
                new_val = parent + '/' + font_remap[fname]
        updated[key] = new_val
    theme_name = src.stem
    prefix     = rockbox_prefix.rstrip('/')
    defaults   = {
        'wps':  updated.get('wps',  f'{prefix}/.rockbox/wps/{theme_name}.wps'),
        'font': updated.get('font', '-'),
    }
    for req_key, fallback in REQUIRED_CFG_KEYS:
        if req_key not in updated:
            updated[req_key] = defaults.get(req_key) or fallback or '-'
    out_lines = []
    for line in lines:
        s = line.strip()
        if s.startswith('#') or s == '':
            out_lines.append(line)
        else:
            break
    out_lines.append('')
    emitted = set()
    for req_key, _ in REQUIRED_CFG_KEYS:
        out_lines.append(f'{req_key}: {updated[req_key]}')
        emitted.add(req_key)
    extra = [k for k in existing if k not in emitted]
    if extra:
        out_lines.append('')
        for k in extra:
            out_lines.append(f'{existing[k][0]}: {updated[k]}')
    out_lines.append('')
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text('\n'.join(out_lines), encoding="utf-8")


# ── Image conversion ──────────────────────────────────────────────────────────

def convert_image(src, dst, frame_count, sx, sy, icon_max_px=DEFAULT_ICON_MAX_PX):
    import math
    from io import BytesIO

    raw_bytes = src.read_bytes()
    dst.parent.mkdir(parents=True, exist_ok=True)

    # Load via BytesIO — avoids PIL's mmap path which fails on some Rockbox BMPs
    # whose headers claim a size that doesn't match the file's actual byte count.
    try:
        img = Image.open(BytesIO(raw_bytes))
        img.load()
    except Exception:
        # PIL can't decode this image at all; copy it unscaled so the theme
        # still loads on device (Rockbox will just see the original resolution).
        dst.write_bytes(raw_bytes)
        return f"[img ] {src.name:38s} (undecodable — copied as-is)"

    orig_w, orig_h = img.size
    new_w    = round(orig_w * sx)
    scaled_h = round(orig_h * sy)

    if frame_count > 1:
        # Compute per-frame height; ceil is preferred but must not make the
        # total exceed scaled_h (which would overflow PIL's internal buffer).
        fh_ceil  = math.ceil((orig_h / frame_count) * sy)
        fh_floor = max(1, fh_ceil - 1)
        frame_h_new = fh_ceil if fh_ceil * frame_count <= scaled_h else fh_floor
        new_h       = frame_h_new * frame_count
    else:
        new_h = scaled_h

    is_icon  = (orig_w <= icon_max_px or orig_h <= icon_max_px)
    resample = Image.NEAREST if is_icon else Image.LANCZOS

    try:
        if img.mode == "P":
            out = img.convert("RGBA").resize((new_w, new_h), resample) \
                     .quantize(colors=256, method=Image.Quantize.FASTOCTREE)
        else:
            out = img.resize((new_w, new_h), resample)
        fmt = "BMP" if src.suffix.lower() == ".bmp" else "PNG"
        out.save(dst, format=fmt)
    except Exception:
        # Resize/save failed despite successful load; copy original as fallback.
        dst.write_bytes(raw_bytes)
        note = f" ({frame_count}f×{orig_h//frame_count}px)" if frame_count > 1 else ""
        return f"[img ] {src.name:38s} {orig_w}×{orig_h} (resize failed — copied){note}"

    note = f" ({frame_count}f×{new_h//frame_count}px)" if frame_count > 1 else ""
    filt = "NEAREST" if is_icon else "LANCZOS"
    return f"[img ] {src.name:38s} {orig_w}×{orig_h} → {new_w}×{new_h}{note}  [{filt}]"


# ── Core pipeline ─────────────────────────────────────────────────────────────

def process_theme_dir(src_dir, dst_dir, src_wh, dst_wh,
                      extra_font_dir=None,
                      rockbox_prefix=DEFAULT_ROCKBOX_PREFIX,
                      icon_max_px=DEFAULT_ICON_MAX_PX,
                      img_filter="LANCZOS",
                      has_touchscreen: bool = False,
                      log=print):
    """
    Convert a theme directory. Yields (done, total) progress tuples.

    Parameters
    ----------
    src_dir        : Path  — input theme root
    dst_dir        : Path  — output theme root
    src_wh         : (int,int) — source resolution
    dst_wh         : (int,int) — target resolution
    extra_font_dir : Path|None — pre-built fonts for remapping
    rockbox_prefix : str  — prefix written into CFG paths (e.g. "/sdcard")
    icon_max_px    : int  — images ≤ this px use NEAREST resampling
    img_filter     : str  — "LANCZOS" or "NEAREST" for non-icon images
    log            : callable — receives str log messages
    """
    scale_fn, sx, sy = make_scaler(src_wh, dst_wh)
    patterns         = build_patterns(scale_fn)
    log(f"Scale  : {sx:.4f} × {sy:.4f}")
    log(f"Prefix : {rockbox_prefix}")

    dst_font_dir = extra_font_dir or (dst_dir / ".rockbox" / "fonts")
    src_font_dir = src_dir / ".rockbox" / "fonts"
    if not src_font_dir.is_dir():
        src_font_dir = src_dir / "fonts"

    font_remap = build_font_remap(src_font_dir, dst_font_dir, sy)
    if font_remap:
        log(f"Font remaps ({len(font_remap)}):")
        for old, new in sorted(font_remap.items()):
            log(f"  {old}  →  {new}")

    log("Scanning frame-strip images…")
    frame_counts = extract_frame_counts(src_dir)
    for fname, n in sorted(frame_counts.items()):
        if n > 1:
            log(f"  {fname}: {n} frames")

    non_icon_resample = Image.LANCZOS if img_filter == "LANCZOS" else Image.NEAREST
    total = sum(1 for f in src_dir.rglob("*") if f.is_file())
    done  = 0

    for src_file in sorted(src_dir.rglob("*")):
        if not src_file.is_file():
            continue
        rel      = src_file.relative_to(src_dir)
        dst_file = dst_dir / rel
        ext      = src_file.suffix.lower()
        done    += 1

        if ext in SKIN_EXTENSIONS:
            try:
                text = src_file.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                text = src_file.read_text(encoding="latin-1")
            lines     = text.splitlines(keepends=True)
            converted = [convert_skin_line(l, patterns) for l in lines]
            out_text  = apply_font_remap_to_skin("".join(converted), font_remap)
            dst_file.parent.mkdir(parents=True, exist_ok=True)
            dst_file.write_text(out_text, encoding="utf-8")
            log(f"[skin] {src_file.name}")

        elif ext == ".cfg":
            convert_cfg_file(src_file, dst_file, src_wh, dst_wh,
                             font_remap, rockbox_prefix)
            log(f"[cfg ] {src_file.name}")

        elif ext in IMAGE_EXTENSIONS:
            frames = frame_counts.get(src_file.name.lower(), 1)
            msg    = convert_image(src_file, dst_file, frames, sx, sy, icon_max_px)
            log(msg)

        else:
            dst_file.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src_file, dst_file)
            if ext not in {".fnt", ".gc", ""}:
                log(f"[copy] {rel}")

        yield done, total

    _run_validation(dst_dir, dst_wh, has_touchscreen, log)


def process_zip(src_zip, dst_dir, src_wh, dst_wh,
                extra_font_dir=None,
                rockbox_prefix=DEFAULT_ROCKBOX_PREFIX,
                icon_max_px=DEFAULT_ICON_MAX_PX,
                img_filter="LANCZOS",
                output_suffix="_360p",
                has_touchscreen: bool = False,
                log=print):
    """
    Extract a theme ZIP, convert it, repack as a new ZIP.
    Yields (done, total) progress tuples.
    Returns the Path of the output ZIP.
    """
    # Use a proper cross-platform temp directory
    tmp_base = Path(tempfile.mkdtemp(prefix="rb_conv_"))
    tmp_src  = tmp_base / "src"
    tmp_dst  = tmp_base / "dst"
    tmp_src.mkdir()
    tmp_dst.mkdir()

    try:
        with zipfile.ZipFile(src_zip, "r") as z:
            z.extractall(tmp_src)

        yield from process_theme_dir(
            tmp_src, tmp_dst, src_wh, dst_wh,
            extra_font_dir, rockbox_prefix, icon_max_px, img_filter,
            has_touchscreen, log)

        suffix  = output_suffix or f"_{dst_wh[0]}x{dst_wh[1]}"
        out_zip = dst_dir / (src_zip.stem + suffix + ".zip")
        dst_dir.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(out_zip, "w", zipfile.ZIP_DEFLATED) as z:
            for f in sorted(tmp_dst.rglob("*")):
                if f.is_file():
                    z.write(f, f.relative_to(tmp_dst))
        log(f"\n✅  Saved → {out_zip}")
        _run_validation(tmp_dst, dst_wh, has_touchscreen, log)
        return out_zip

    finally:
        shutil.rmtree(tmp_base, ignore_errors=True)



# ══════════════════════════════════════════════════════════════════════════════
# VALIDATOR  — post-conversion checks
# ══════════════════════════════════════════════════════════════════════════════

_WARN_ORDER = {"error": 0, "warning": 1, "info": 2}


def validate_theme_dir(theme_dir: Path, dst_wh: tuple,
                       has_touchscreen: bool = False) -> list:
    """
    Inspect a converted theme directory and return a list of issues.
    Each issue is a dict: {level, code, file, message, fix}
      level: "error" | "warning" | "info"

    Parameters
    ----------
    theme_dir       : converted theme root directory
    dst_wh          : (width, height) of the target screen
    has_touchscreen : True if the target device has a touch display.
                      When False, missing %T tags are not reported.
    """
    sw, sh = dst_wh
    issues = []

    def warn(level, code, file, message, fix=""):
        issues.append({"level": level, "code": code,
                        "file": str(file), "message": message, "fix": fix})

    skin_files = (list(theme_dir.rglob("*.wps"))  +
                  list(theme_dir.rglob("*.rwps")) +
                  list(theme_dir.rglob("*.sbs"))  +
                  list(theme_dir.rglob("*.rsbs")) +
                  list(theme_dir.rglob("*.fms")))

    for sf in skin_files:
        rel = sf.relative_to(theme_dir)
        try:
            text = sf.read_text(encoding="utf-8", errors="replace")
        except Exception:
            continue
        _check_vp_overflow(text, rel, sw, sh, warn)
        if has_touchscreen:
            _check_touch_regions(text, rel, warn)
        _check_font_slots(text, rel, warn)
        _check_image_refs(text, rel, theme_dir, warn)
        _check_frame_div(text, rel, theme_dir, warn)
        _check_pb_size(text, rel, theme_dir, warn)

    for cf in theme_dir.rglob("*.cfg"):
        rel = cf.relative_to(theme_dir)
        try:
            text = cf.read_text(encoding="utf-8", errors="replace")
        except Exception:
            continue
        _check_cfg(text, rel, warn)

    issues.sort(key=lambda w: _WARN_ORDER.get(w["level"], 9))
    return issues


# ── Helpers ───────────────────────────────────────────────────────────────────

def _pi(v):
    try:
        return int(str(v).strip())
    except (ValueError, TypeError):
        return None


def _img_exists(fname, skin_dir, stem_dir):
    return (skin_dir / fname).exists() or (stem_dir / fname).exists()


# ── Checks ────────────────────────────────────────────────────────────────────

def _check_vp_overflow(text, rel, sw, sh, warn):
    """Viewports exceeding screen bounds → safe-mode crash."""
    VP = re.compile(
        r"%V(?:l|i|B)?\s*"
        r"(?:\([^,)]*,)?"
        r"\(?\s*(-?\d+|-)\s*[,|]"
        r"\s*(-?\d+|-)\s*[,|]"
        r"\s*(-?\d+|-)\s*[,|]"
        r"\s*(-?\d+|-)"
    )
    for m in VP.finditer(text):
        x, y, w, h = (_pi(m.group(1)), _pi(m.group(2)),
                      _pi(m.group(3)), _pi(m.group(4)))
        if None in (x, y, w, h) or w == -1 or h == -1:
            continue
        ax = sw + x if x < 0 else x
        ay = sh + y if y < 0 else y
        aw = sw + w if w < 0 else w
        ah = sh + h if h < 0 else h
        tag = m.group(0)[:60].rstrip()
        if aw > 0 and ax + aw > sw:
            warn("error", "VIEWPORT_OVERFLOW_X", rel,
                 f"Viewport right edge {ax+aw}px > screen width {sw}px.\n"
                 f"  Tag: {tag}",
                 f"Reduce x or width so x+w ≤ {sw}.")
        if ah > 0 and ay + ah > sh:
            warn("error", "VIEWPORT_OVERFLOW_Y", rel,
                 f"Viewport bottom {ay+ah}px > screen height {sh}px.\n"
                 f"  Tag: {tag}",
                 f"Reduce y or height so y+h ≤ {sh}.")


def _check_touch_regions(text, rel, warn):
    """WPS missing %T touch regions on a touchscreen device."""
    if rel.suffix.lower() not in (".wps", ".rwps"):
        return
    if not re.search(r"%T\s*[|(]", text):
        warn("warning", "NO_TOUCH_REGIONS", rel,
             "No %T touch regions found. This target device has a touchscreen "
             "— without touch regions WPS navigation is inaccessible and "
             "some firmware builds will fall back to safe mode.",
             "Add %T(x,y,w,h,action) regions for play/pause, seek, volume.")


def _check_font_slots(text, rel, warn):
    """Skin font slot used in viewport but never loaded via %Fl."""
    loaded = {0, 1}
    for m in re.finditer(r"%Fl\s*[|(]\s*(\d+)\s*[,|]", text):
        loaded.add(int(m.group(1)))
    # Match %V(x,y,w,h,SLOT) — slot is a small integer 2-9
    VP_SLOT = re.compile(
        r"%V(?:l|i|B)?\s*(?:\([^,)]*,)?\(?"
        r"\s*-?\d+\s*[,|]\s*-?\d+\s*[,|]"
        r"\s*-?\d+\s*[,|]\s*-?\d+\s*[,|]"
        r"\s*([2-9])\s*(?:[,|)]|$)"   # font slot 2-9 only
    )
    for m in VP_SLOT.finditer(text):
        slot = int(m.group(1))
        if slot not in loaded:
            warn("error", "FONT_SLOT_NOT_LOADED", rel,
                 f"Viewport references font slot {slot} but "
                 f"%Fl({slot},...) is never called in this file. "
                 f"Rockbox will fall back to safe mode.",
                 f"Add '%Fl({slot},your-font.fnt)' before the viewport.")


def _check_image_refs(text, rel, theme_dir, warn):
    """Images referenced in %xl/%X that don't exist on disk."""
    skin_dir = (theme_dir / rel.parent).resolve()
    stem_dir = skin_dir / rel.stem

    for m in re.finditer(r"%xl\s*[|(][^,|)]+[,|]([^,|)]+)[,|]", text):
        fname = m.group(1).strip()
        if not fname or fname == "-":
            continue
        if not _img_exists(fname, skin_dir, stem_dir):
            warn("error", "MISSING_IMAGE", rel,
                 f"Image '{fname}' referenced in %xl not found on disk. "
                 f"Rockbox cannot load the skin.",
                 f"Ensure '{fname}' exists in {rel.parent}/ "
                 f"or {rel.parent}/{rel.stem}/")

    for m in re.finditer(r"%X\s*\(([^)]+)\)", text):
        fname = m.group(1).strip()
        if not _img_exists(fname, skin_dir, stem_dir):
            warn("error", "MISSING_BACKDROP", rel,
                 f"Backdrop '{fname}' referenced in %X not found.",
                 f"Add '{fname}' to {rel.parent}/ or {rel.parent}/{rel.stem}/")


def _check_frame_div(text, rel, theme_dir, warn):
    """Frame-strip image height not divisible by frame count."""
    skin_dir = (theme_dir / rel.parent).resolve()
    stem_dir = skin_dir / rel.stem
    pat = re.compile(
        r"%xl\s*[|(][^,|)]+[,|]([^,|)]+)[,|]-?\d+[,|]-?\d+(?:[,|](\d+))?")
    for m in pat.finditer(text):
        fname  = m.group(1).strip()
        frames = int(m.group(2)) if m.group(2) else 1
        if frames <= 1:
            continue
        p = (skin_dir / fname) if (skin_dir / fname).exists() else (stem_dir / fname)
        if not p.exists():
            continue
        try:
            h = Image.open(p).size[1]
            if h % frames != 0:
                correct = (h // frames) * frames
                warn("error", "FRAME_NOT_DIVISIBLE", rel,
                     f"'{fname}': height {h}px ÷ {frames} frames = "
                     f"{h/frames:.2f}px (fractional). "
                     f"Battery/volume indicators will be garbled.",
                     f"Resize '{fname}' to {correct}px tall "
                     f"({frames} × {correct//frames}px per frame).")
        except Exception:
            pass


def _check_pb_size(text, rel, theme_dir, warn):
    """Progress bar image width mismatches %pb tag width."""
    skin_dir = (theme_dir / rel.parent).resolve()
    stem_dir = skin_dir / rel.stem
    xl_map = {}
    for m in re.finditer(r"%xl\s*[|(]([^,|)]+)[,|]([^,|)]+)[,|]", text):
        xl_map[m.group(1).strip()] = m.group(2).strip()
    PB = re.compile(
        r"%pb\s*[|(](-?\d+|-)[,|](-?\d+|-)[,|](-?\d+|-)[,|](-?\d+|-)"
        r"(?:[,|]([^,|)\n]+)(?:[,|]([^,|)\n]+)(?:[,|]([^,|)\n]+))?)?)?")
    for m in PB.finditer(text):
        w = _pi(m.group(3))
        if not w or w <= 0:
            continue
        for label in [g.strip() for g in m.groups()[4:] if g]:
            fname = xl_map.get(label)
            if not fname:
                continue
            p = (skin_dir/fname) if (skin_dir/fname).exists() else (stem_dir/fname)
            if not p.exists():
                continue
            try:
                iw = Image.open(p).size[0]
                if iw != w:
                    warn("warning", "PB_WIDTH_MISMATCH", rel,
                         f"Progress bar image '{fname}' is {iw}px wide "
                         f"but %pb specifies {w}px. "
                         f"Bar may clip or leave gaps.",
                         f"Resize '{fname}' to {w}px wide, "
                         f"or change %pb width to {iw}.")
            except Exception:
                pass


def _check_cfg(text, rel, warn):
    """Common CFG issues that break theme loading on Y1."""
    kv = {}
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("#") or ":" not in s:
            continue
        k, _, v = s.partition(":")
        kv[k.strip().lower()] = v.split("#")[0].strip()

    font_val = kv.get("font", "")
    if not font_val or font_val == "-":
        warn("info", "NO_MENU_FONT", rel,
             "font: is not set — menus will use the built-in system font. "
             "If the SBS uses custom font slots, menu text may be wrong size.",
             "Set: font: /sdcard/.rockbox/fonts/your-font.fnt")

    for key in ("wps", "sbs", "fms", "iconset", "viewers iconset",
                "backdrop", "font"):
        val = kv.get(key, "")
        if val and val != "-" and not val.startswith("/sdcard"):
            warn("warning", "BAD_CFG_PATH", rel,
                 f"'{key}:' does not start with /sdcard. "
                 f"Y1 mounts its card at /sdcard — file may not be found.\n"
                 f"  Value: {val}",
                 f"Change to: {key}: /sdcard/.rockbox/...")

    if kv.get("show icons") == "on":
        if not kv.get("iconset") or kv.get("iconset") == "-":
            warn("warning", "ICONS_ON_NO_ICONSET", rel,
                 "'show icons: on' but no iconset specified. "
                 "Will fall back to default Rockbox icons.",
                 "Set: iconset: /sdcard/.rockbox/icons/your-icons.bmp "
                 "or set: show icons: off")


def _format_warnings(issues: list, log=print):
    """Write validation results to a log callable."""
    if not issues:
        log("✅  Validation passed — no issues found")
        return
    errors   = [w for w in issues if w["level"] == "error"]
    warnings = [w for w in issues if w["level"] == "warning"]
    infos    = [w for w in issues if w["level"] == "info"]
    log(f"\n── Validation: {len(errors)} error(s)  "
        f"{len(warnings)} warning(s)  {len(infos)} note(s) ──")
    icons = {"error": "❌", "warning": "⚠ ", "info": "ℹ "}
    for w in issues:
        log(f"{icons.get(w['level'],'  ')} [{w['code']}]  {w['file']}")
        log(f"   {w['message']}")
        if w["fix"]:
            log(f"   Fix: {w['fix']}")



def _run_validation(theme_dir: Path, dst_wh: tuple,
                    has_touchscreen: bool, log):
    try:
        issues = validate_theme_dir(theme_dir, dst_wh, has_touchscreen)
        _format_warnings(issues, log)
    except Exception as e:
        log(f'[warn] Validation step failed: {e}')


# ══════════════════════════════════════════════════════════════════════════════
# GUI
# ══════════════════════════════════════════════════════════════════════════════

import tkinter as tk
from tkinter import ttk, filedialog, messagebox

CONFIG_PATH = Path.home() / ".rb_theme_converter" / "config.json"

_CFG_DEFAULTS = {
    "rockbox_prefix": "/sdcard",
    "output_suffix":  "_360p",
    "img_filter":     "LANCZOS",
    "icon_max_px":    32,
    "show_icons":     "off",
    "statusbar":      "off",
    "scrollbar":      "off",
    "selector_type":  "bar (inverse)",
    "has_touchscreen": False,
}

def _load_config() -> dict:
    try:
        if CONFIG_PATH.exists():
            return {**_CFG_DEFAULTS, **json.loads(CONFIG_PATH.read_text())}
    except Exception:
        pass
    return dict(_CFG_DEFAULTS)

def _save_config(data: dict) -> None:
    try:
        CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
        CONFIG_PATH.write_text(json.dumps(data, indent=2))
    except Exception:
        pass

# ── Cross-platform font selection ─────────────────────────────────────────────
def _pick_font(candidates, size, *styles):
    """Return the first available font family from candidates."""
    import tkinter.font as tkfont
    try:
        available = set(tkfont.families())
    except Exception:
        available = set()
    for name in candidates:
        if name in available:
            return (name, size) + styles
    return ("TkDefaultFont", size) + styles

def _pick_mono(candidates, size, *styles):
    import tkinter.font as tkfont
    try:
        available = set(tkfont.families())
    except Exception:
        available = set()
    for name in candidates:
        if name in available:
            return (name, size) + styles
    return ("TkFixedFont", size) + styles

# Palette
BG      = "#0D0F10"
PANEL   = "#161A1D"
BORDER  = "#252A2E"
ACCENT  = "#E12D47"
ACCENT2 = "#4EC94E"
MUTED   = "#5A6370"
FG      = "#E8E6E1"
FG2     = "#A8A5A0"
LOG_BG  = "#0A0C0D"


class DropZone(tk.Frame):
    def __init__(self, parent, label, mode="file", filetypes=None, **kw):
        super().__init__(parent, bg=PANEL, highlightbackground=BORDER,
                         highlightthickness=1, **kw)
        self.mode      = mode
        self.filetypes = filetypes or []
        self._path     = tk.StringVar(value="— not set —")
        self._real     = None
        self.columnconfigure(0, weight=1)

        tk.Label(self, text=label, bg=PANEL, fg=FG2).grid(
            row=0, column=0, sticky="w", padx=10, pady=(8, 2))
        tk.Frame(self, bg=BORDER, height=1).grid(
            row=1, column=0, columnspan=2, sticky="ew", padx=10)
        self._lbl = tk.Label(self, textvariable=self._path,
                             bg=PANEL, fg=MUTED, anchor="w",
                             cursor="hand2", wraplength=340)
        self._lbl.grid(row=2, column=0, sticky="ew", padx=10, pady=2)
        self._lbl.bind("<Button-1>", lambda _: self._browse())
        tk.Button(self, text="Browse…", command=self._browse,
                  bg=BORDER, fg=FG, bd=0, cursor="hand2",
                  activebackground=ACCENT, activeforeground=FG,
                  padx=10, pady=4).grid(row=2, column=1, padx=(0, 10), pady=4)

    def _browse(self):
        if self.mode == "file":
            p = filedialog.askopenfilename(
                filetypes=self.filetypes or [("All files", "*.*")])
        else:
            p = filedialog.askdirectory()
        if p:
            self.set(p)

    def set(self, path):
        p = Path(path)
        s = str(p)
        self._real = s
        self._path.set(("…" + s[-50:]) if len(s) > 53 else s)
        self._lbl.config(fg=FG)

    def get(self):
        return self._real


class ResSelector(tk.Frame):
    PRESETS = [
        ("320 × 240  (240p)", "320x240"),
        ("480 × 360  (360p · Y1)", "480x360"),
        ("640 × 480  (480p)", "640x480"),
        ("320 × 480  (iPod Video)", "320x480"),
        ("Custom…", "custom"),
    ]

    def __init__(self, parent, label, default="320x240", **kw):
        super().__init__(parent, bg=PANEL, **kw)
        self.columnconfigure(1, weight=1)
        tk.Label(self, text=label, bg=PANEL, fg=FG2).grid(
            row=0, column=0, sticky="w", padx=(10, 6), pady=6)
        names = [p[0] for p in self.PRESETS]
        self._combo = ttk.Combobox(self, values=names, state="readonly", width=24)
        for i, (_, v) in enumerate(self.PRESETS):
            if v == default:
                self._combo.current(i)
                break
        self._combo.grid(row=0, column=1, sticky="ew", padx=(0, 10))
        self._combo.bind("<<ComboboxSelected>>", self._on_sel)

        cf = tk.Frame(self, bg=PANEL)
        cf.grid(row=1, column=0, columnspan=2, sticky="ew", padx=10, pady=(0, 6))
        for t in ("W:", "H:"):
            tk.Label(cf, text=t, bg=PANEL, fg=FG2).pack(side="left")
            e = tk.Entry(cf, width=6, bg=BORDER, fg=FG, insertbackground=FG,
                         bd=0, relief="flat")
            e.pack(side="left", padx=(2, 8))
            setattr(self, "_" + t[0].lower(), e)
        self._cf = cf
        cf.grid_remove()

    def _on_sel(self, _):
        _, v = self.PRESETS[self._combo.current()]
        if v == "custom":
            self._cf.grid()
        else:
            self._cf.grid_remove()

    def get(self):
        _, v = self.PRESETS[self._combo.current()]
        if v == "custom":
            try:
                return (int(self._w.get()), int(self._h.get()))
            except ValueError:
                raise ValueError("Custom resolution: W and H must be integers")
        w, h = v.split("x")
        return (int(w), int(h))


class LogPane(tk.Frame):
    TAGS = {
        "ok":     {"foreground": ACCENT2},
        "err":    {"foreground": "#FF5555"},
        "info":   {"foreground": FG2},
        "head":   {"foreground": FG},
        "accent": {"foreground": ACCENT},
    }

    def __init__(self, parent, font_mono, **kw):
        super().__init__(parent, bg=LOG_BG, **kw)
        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)
        self._t = tk.Text(self, bg=LOG_BG, fg=ACCENT2, font=font_mono,
                          wrap="word", state="disabled", bd=0,
                          selectbackground=BORDER, insertbackground=FG,
                          relief="flat", padx=10, pady=8)
        self._t.grid(row=0, column=0, sticky="nsew")
        sb = ttk.Scrollbar(self, command=self._t.yview)
        sb.grid(row=0, column=1, sticky="ns")
        self._t.config(yscrollcommand=sb.set)
        for tag, cfg in self.TAGS.items():
            self._t.tag_config(tag, **cfg)
        self._t.tag_config("head", font=(font_mono[0], font_mono[1], "bold"))

    def write(self, msg, tag="ok"):
        self._t.config(state="normal")
        self._t.insert("end", msg + "\n", tag)
        self._t.see("end")
        self._t.config(state="disabled")

    def clear(self):
        self._t.config(state="normal")
        self._t.delete("1.0", "end")
        self._t.config(state="disabled")


class SettingsFrame(tk.LabelFrame):
    """Collapsible panel exposing all conversion parameters."""

    def __init__(self, parent, font_ui, font_mono, **kw):
        super().__init__(parent, text="Advanced Settings",
                         bg=BG, fg=FG2, bd=1, relief="flat",
                         highlightbackground=BORDER, **kw)
        self.columnconfigure(1, weight=1)
        self._font_ui   = font_ui
        self._font_mono = font_mono
        self._build()

    def _row(self, label, widget_factory, row, tip=None):
        tk.Label(self, text=label, bg=BG, fg=FG2,
                 font=self._font_ui).grid(row=row, column=0, sticky="w",
                                          padx=(8, 6), pady=3)
        w = widget_factory(self)
        w.grid(row=row, column=1, sticky="ew", padx=(0, 8), pady=3)
        if tip:
            tk.Label(self, text=tip, bg=BG, fg=MUTED,
                     font=(self._font_ui[0], 7),
                     justify="left").grid(row=row, column=2, sticky="w",
                                          padx=(0, 8))
        return w

    def _entry(self, default):
        def factory(p):
            e = tk.Entry(p, bg=BORDER, fg=FG, insertbackground=FG,
                         bd=0, relief="flat", font=self._font_mono, width=22)
            e.insert(0, default)
            return e
        return factory

    def _combo(self, values, default):
        def factory(p):
            c = ttk.Combobox(p, values=values, state="readonly", width=20)
            c.set(default)
            return c
        return factory

    def _spinbox(self, from_, to, default):
        def factory(p):
            s = tk.Spinbox(p, from_=from_, to=to, width=6,
                           bg=BORDER, fg=FG, insertbackground=FG,
                           buttonbackground=BORDER, relief="flat",
                           font=self._font_mono)
            s.delete(0, "end")
            s.insert(0, str(default))
            return s
        return factory

    def _build(self):
        r = 0
        self._prefix  = self._row("SD card prefix",
            self._entry(DEFAULT_ROCKBOX_PREFIX), r,
            "Path prefix for CFG rock­box paths"); r += 1

        self._suffix  = self._row("Output suffix",
            self._entry("_360p"), r,
            "Appended to output ZIP name"); r += 1

        self._filter  = self._row("Image filter",
            self._combo(["LANCZOS", "NEAREST", "BILINEAR", "BICUBIC"], "LANCZOS"), r,
            "Resampling for non-icon images"); r += 1

        self._icon_px = self._row("Icon threshold (px)",
            self._spinbox(8, 128, DEFAULT_ICON_MAX_PX), r,
            "Images ≤ this size use NEAREST"); r += 1

        self._show_icons = self._row("show icons default",
            self._combo(["off", "on"], "off"), r,
            "Default value written to CFG"); r += 1

        self._statusbar = self._row("statusbar default",
            self._combo(["off", "on", "top", "bottom"], "off"), r); r += 1

        self._scrollbar = self._row("scrollbar default",
            self._combo(["off", "on"], "off"), r); r += 1

        self._selector = self._row("selector type default",
            self._combo(["bar (inverse)", "bar (filled)", "pointer", "color bar",
                         "gradient bar"], "bar (inverse)"), r); r += 1

        tk.Label(self, text="Target device", bg=BG, fg=FG2,
                 font=self._font_ui).grid(row=r, column=0, sticky="w",
                                          padx=(8,6), pady=3)
        self._has_touch = tk.BooleanVar(value=False)
        cb = tk.Checkbutton(self, text="Has touchscreen",
                            variable=self._has_touch,
                            bg=BG, fg=FG, selectcolor=BORDER,
                            activebackground=BG, activeforeground=FG,
                            font=self._font_ui, anchor='w')
        cb.grid(row=r, column=1, sticky='w', padx=(0,8), pady=3)
        tk.Label(self, text="Enable touch region validation", bg=BG, fg=MUTED,
                 font=(self._font_ui[0], 7)).grid(row=r, column=2, sticky='w',
                                                   padx=(0,8))
        r += 1

        # ── Config toolbar ────────────────────────────────────────────────────
        tk.Frame(self, bg=BORDER, height=1).grid(
            row=r, column=0, columnspan=3, sticky="ew", padx=8, pady=(12, 4))
        r += 1
        tb = tk.Frame(self, bg=BG)
        tb.grid(row=r, column=0, columnspan=3, sticky="ew", padx=8, pady=(0, 8))
        def _mkbtn(text, cmd):
            return tk.Button(tb, text=text, command=cmd, bg=BORDER, fg=FG, bd=0,
                             padx=10, pady=5, cursor="hand2", relief="flat",
                             font=self._font_ui,
                             activebackground=ACCENT, activeforeground=FG)
        _mkbtn("💾 Save",  self._cfg_save).pack(side="left", padx=(0, 6))
        _mkbtn("📂 Load",  self._cfg_load).pack(side="left", padx=(0, 6))
        _mkbtn("↺ Reset", self._cfg_reset).pack(side="left")
        self._cfg_lbl = tk.Label(tb, text="", bg=BG, fg=MUTED,
                                  font=(self._font_ui[0], 7))
        self._cfg_lbl.pack(side="left", padx=(12, 0))
        r += 1

    # ── Config helpers ────────────────────────────────────────────────────────
    def _cfg_status(self, msg, color=None):
        self._cfg_lbl.config(text=msg, fg=color or MUTED)
        self.after(3000, lambda: (
            self._cfg_lbl.config(text="") if self.winfo_exists() else None))

    def to_dict(self) -> dict:
        return {
            "rockbox_prefix":  self._prefix.get().strip(),
            "output_suffix":   self._suffix.get().strip(),
            "img_filter":      self._filter.get(),
            "icon_max_px":     self._icon_px.get(),
            "show_icons":      self._show_icons.get(),
            "statusbar":       self._statusbar.get(),
            "scrollbar":       self._scrollbar.get(),
            "selector_type":   self._selector.get(),
            "has_touchscreen": self._has_touch.get(),
        }

    def load_from(self, data: dict) -> None:
        def _set(w, v):
            if isinstance(w, (tk.Entry, tk.Spinbox)):
                w.delete(0, "end"); w.insert(0, str(v))
            elif isinstance(w, ttk.Combobox):
                w.set(str(v))
        _set(self._prefix,     data.get("rockbox_prefix", "/sdcard"))
        _set(self._suffix,     data.get("output_suffix",  "_360p"))
        _set(self._filter,     data.get("img_filter",     "LANCZOS"))
        _set(self._icon_px,    data.get("icon_max_px",    32))
        _set(self._show_icons, data.get("show_icons",     "off"))
        _set(self._statusbar,  data.get("statusbar",      "off"))
        _set(self._scrollbar,  data.get("scrollbar",      "off"))
        _set(self._selector,   data.get("selector_type",  "bar (inverse)"))
        self._has_touch.set(bool(data.get("has_touchscreen", False)))

    def _cfg_save(self):
        _save_config(self.to_dict())
        self._cfg_status(f"Saved → {CONFIG_PATH.name}", ACCENT2)

    def _cfg_load(self):
        p = filedialog.askopenfilename(
            title="Load config",
            initialdir=str(CONFIG_PATH.parent),
            filetypes=[("JSON config", "*.json"), ("All files", "*.*")])
        if p:
            try:
                self.load_from({**_CFG_DEFAULTS, **json.loads(Path(p).read_text())})
                self._cfg_status(f"Loaded {Path(p).name}", ACCENT2)
            except Exception as e:
                self._cfg_status(f"Load failed: {e}", "#FF5555")

    def _cfg_reset(self):
        self.load_from(_CFG_DEFAULTS)
        self._cfg_status("Reset to defaults")

    def get(self):
        # Patch REQUIRED_CFG_KEYS defaults with current UI values
        overrides = {
            "show icons":    self._show_icons.get(),
            "statusbar":     self._statusbar.get(),
            "scrollbar":     self._scrollbar.get(),
            "selector type": self._selector.get(),
        }
        # Build a patched version of REQUIRED_CFG_KEYS
        patched = []
        for key, default in REQUIRED_CFG_KEYS:
            patched.append((key, overrides.get(key, default)))

        return {
            "rockbox_prefix": self._prefix.get().strip() or DEFAULT_ROCKBOX_PREFIX,
            "output_suffix":  self._suffix.get().strip() or "_360p",
            "img_filter":     self._filter.get(),
            "icon_max_px":     int(self._icon_px.get()),
            "has_touchscreen": self._has_touch.get(),
            "cfg_keys":        patched,
        }


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Rockbox Theme Converter")
        self.configure(bg=BG)
        self.resizable(True, True)
        self.minsize(700, 580)
        self.geometry("960x680")
        self._running = False

        # Resolve fonts after Tk is initialised
        self._font_ui   = _pick_font(
            ["Segoe UI", "SF Pro Text", "Ubuntu", "Helvetica"], 9)
        self._font_mono = _pick_mono(
            ["Consolas", "Menlo", "DejaVu Sans Mono",
             "Ubuntu Mono", "Courier New", "Courier"], 9)
        self._font_h1 = (self._font_ui[0], 13, "bold")
        self._font_h2 = (self._font_ui[0], 10, "bold")

        self._build_ui()
        self._apply_styles()

    # ── Styles ────────────────────────────────────────────────────────────────
    def _apply_styles(self):
        s = ttk.Style(self)
        s.theme_use("default")
        for widget in ("TCombobox",):
            s.configure(widget, fieldbackground=PANEL, background=PANEL,
                        foreground=FG, selectbackground=BORDER,
                        selectforeground=FG, arrowcolor=FG2)
            s.configure("TCombobox.Popdown.Frame", background=PANEL)
            s.configure("TCombobox.Listbox", background=PANEL, foreground=FG,
                        selectbackground=ACCENT, selectforeground=FG)
            s.map(widget, fieldbackground=[("readonly", PANEL)])
        s.configure("Vertical.TScrollbar",
                    background=BORDER, troughcolor=LOG_BG,
                    arrowcolor=MUTED, borderwidth=0)
        s.configure("prog.Horizontal.TProgressbar",
                    troughcolor=BORDER, background=ACCENT,
                    borderwidth=0, thickness=4)

    # ── Layout ────────────────────────────────────────────────────────────────
    def _build_ui(self):
        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)

        # Header
        hdr = tk.Frame(self, bg=PANEL)
        hdr.grid(row=0, column=0, sticky="ew")
        hdr.columnconfigure(1, weight=1)
        logo = tk.Canvas(hdr, width=40, height=40, bg=PANEL, highlightthickness=0)
        logo.grid(row=0, column=0, padx=(14, 8), pady=8)
        self._draw_logo(logo)
        tf = tk.Frame(hdr, bg=PANEL)
        tf.grid(row=0, column=1, sticky="w", pady=8)
        tk.Label(tf, text="Rockbox Theme Converter",
                 bg=PANEL, fg=FG, font=self._font_h1).pack(anchor="w")
        tk.Label(tf, text="Scale themes to any resolution  ·  Y1 / iPod Video / HiFi Walker",
                 bg=PANEL, fg=MUTED,
                 font=(self._font_ui[0], 8)).pack(anchor="w")
        tk.Frame(self, bg=BORDER, height=1).grid(row=0, column=0, sticky="sew")

        # Body: notebook tabs
        nb = ttk.Notebook(self)
        nb.grid(row=1, column=0, sticky="nsew", padx=8, pady=8)

        self._tab_main     = tk.Frame(nb, bg=BG)
        self._tab_settings = tk.Frame(nb, bg=BG)
        nb.add(self._tab_main,     text="  Convert  ")
        nb.add(self._tab_settings, text="  Settings  ")

        self._build_main_tab(self._tab_main)
        self._build_settings_tab(self._tab_settings)

        # Footer
        foot = tk.Frame(self, bg=PANEL)
        foot.grid(row=2, column=0, sticky="ew")
        foot.columnconfigure(1, weight=1)
        self._prog = ttk.Progressbar(foot, style="prog.Horizontal.TProgressbar",
                                     mode="determinate", maximum=100)
        self._prog.grid(row=0, column=0, columnspan=3, sticky="ew",
                        padx=12, pady=(6, 2))
        self._status = tk.Label(foot, text="Idle", bg=PANEL, fg=MUTED,
                                font=(self._font_ui[0], 8))
        self._status.grid(row=1, column=0, sticky="w", padx=12, pady=(0, 6))
        self._btn = tk.Button(
            foot, text="⚙  Convert", command=self._start,
            bg=ACCENT, fg=FG, font=(self._font_ui[0], 10, "bold"),
            bd=0, padx=18, pady=8, cursor="hand2",
            activebackground="#B71C30", activeforeground=FG, relief="flat")
        self._btn.grid(row=1, column=2, padx=12, pady=(0, 8), sticky="e")

    def _build_main_tab(self, parent):
        parent.columnconfigure(0, weight=0, minsize=310)
        parent.columnconfigure(1, weight=1)
        parent.rowconfigure(0, weight=1)

        # Left controls
        left = tk.Frame(parent, bg=BG)
        left.grid(row=0, column=0, sticky="nsew", padx=(8, 4), pady=8)
        left.columnconfigure(0, weight=1)
        self._build_controls(left)

        # Right log
        right = tk.Frame(parent, bg=BG)
        right.grid(row=0, column=1, sticky="nsew", padx=(4, 8), pady=8)
        right.columnconfigure(0, weight=1)
        right.rowconfigure(1, weight=1)
        tk.Label(right, text="Conversion Log", bg=BG, fg=FG2,
                 font=self._font_h2).grid(row=0, column=0, sticky="w",
                                          pady=(0, 4))
        self._log = LogPane(right, self._font_mono)
        self._log.grid(row=1, column=0, sticky="nsew")
        self._log.write("Ready — select a theme and press Convert.", "info")

    def _build_controls(self, parent):
        r = 0
        def section(label):
            nonlocal r
            tk.Label(parent, text=label.upper(), bg=BG, fg=MUTED,
                     font=(self._font_ui[0], 7)).grid(
                         row=r, column=0, sticky="w", pady=(10, 2))
            r += 1

        section("Input")
        self._inp = DropZone(parent, "Theme  (.zip or folder)", mode="file",
                             filetypes=[("ZIP themes", "*.zip"),
                                        ("All files", "*.*")])
        self._inp.grid(row=r, column=0, sticky="ew"); r += 1

        section("Resolution")
        rf = tk.Frame(parent, bg=PANEL, highlightbackground=BORDER,
                      highlightthickness=1)
        rf.grid(row=r, column=0, sticky="ew"); r += 1
        rf.columnconfigure(0, weight=1)
        self._src_res = ResSelector(rf, "From", default="320x240")
        self._src_res.pack(fill="x")
        tk.Label(rf, text="↓", bg=PANEL, fg=ACCENT,
                 font=(self._font_ui[0], 12)).pack()
        self._dst_res = ResSelector(rf, "To", default="480x360")
        self._dst_res.pack(fill="x")

        section("Font Library  (optional)")
        self._fnt = DropZone(parent, "Pre-built target-resolution fonts dir",
                             mode="dir")
        self._fnt.grid(row=r, column=0, sticky="ew"); r += 1
        tk.Label(parent,
                 text="Point at your .rockbox/fonts folder for auto font remapping.",
                 bg=BG, fg=MUTED,
                 font=(self._font_ui[0], 7),
                 justify="left").grid(row=r, column=0, sticky="w",
                                      padx=2, pady=(0, 4)); r += 1

        section("Output")
        self._out = DropZone(parent, "Save converted theme to", mode="dir")
        self._out.grid(row=r, column=0, sticky="ew"); r += 1

    def _build_settings_tab(self, parent):
        parent.columnconfigure(0, weight=1)
        parent.rowconfigure(0, weight=1)
        self._settings = SettingsFrame(parent, self._font_ui, self._font_mono)
        self._settings.grid(row=0, column=0, sticky="nsew", padx=16, pady=16)

    # ── Logo ──────────────────────────────────────────────────────────────────
    def _draw_logo(self, canvas):
        px = 5
        def box(col, row, color=ACCENT):
            x1, y1 = 4 + col*px, 4 + row*px
            canvas.create_rectangle(x1, y1, x1+px-1, y1+px-1, fill=color, outline="")
        for row in range(6): box(0, row)
        for col in (1,2):   box(col, 0)
        for col in (1,2):   box(col, 3)
        box(2,1); box(2,2); box(1,4); box(2,5)
        for row in range(6): box(4, row)
        for col in (5,6):   box(col, 0)
        for col in (5,6):   box(col, 3)
        for col in (5,6):   box(col, 5)
        box(6,1); box(6,2); box(6,4)

    # ── Thread bridge ─────────────────────────────────────────────────────────
    def _log_write(self, msg):
        tag = "ok"
        lo  = msg.lower()
        if "[img" in lo:                              tag = "info"
        elif "[cfg" in lo or "[skin" in lo:           tag = "info"
        elif "✅" in msg or "saved" in lo:            tag = "accent"
        elif "error" in lo or "❌" in msg:            tag = "err"
        elif lo.startswith("font remap") or lo.startswith("scale") or lo.startswith("prefix"):
                                                       tag = "head"
        self.after(0, lambda m=msg, t=tag: self._log.write(m, t))

    def _set_status(self, msg):
        self.after(0, lambda: self._status.config(text=msg))

    def _set_progress(self, pct):
        self.after(0, lambda: self._prog.config(value=pct))

    # ── Convert ───────────────────────────────────────────────────────────────
    def _start(self):
        if self._running:
            return
        inp = self._inp.get()
        if not inp:
            messagebox.showerror("No input", "Select a theme ZIP or folder first.")
            return
        try:
            src_wh = self._src_res.get()
            dst_wh = self._dst_res.get()
        except ValueError as e:
            messagebox.showerror("Resolution", str(e))
            return

        opts = self._settings.get()
        _save_config(self._settings.to_dict())   # autosave on every convert
        import builtins
        builtins.__dict__['REQUIRED_CFG_KEYS'] = opts.pop("cfg_keys")

        out = self._out.get()
        fnt = self._fnt.get()

        self._log.clear()
        self._log.write(
            f"▶  {Path(inp).name}   "
            f"[{src_wh[0]}×{src_wh[1]} → {dst_wh[0]}×{dst_wh[1]}]", "head")
        self._prog.config(value=0)
        self._btn.config(state="disabled", text="Converting…")
        self._running = True

        threading.Thread(
            target=self._worker,
            args=(inp, out, src_wh, dst_wh, fnt, opts),
            daemon=True).start()

    def _worker(self, inp, out, src_wh, dst_wh, fnt_dir, opts):
        try:
            src    = Path(inp)
            fnt    = Path(fnt_dir) if fnt_dir else None
            suffix = opts.pop("output_suffix", "_360p")
            dst    = (Path(out) if out
                      else src.parent / (src.stem + suffix + ("" if src.is_dir() else "")))
            if src.is_dir() and not out:
                dst = src.parent / (src.name + suffix)

            kw = dict(extra_font_dir=fnt, log=self._log_write, **opts)

            if src.is_file() and src.suffix.lower() == ".zip":
                dst_dir = Path(out) if out else src.parent
                gen     = process_zip(src, dst_dir, src_wh, dst_wh,
                                      output_suffix=suffix, **kw)
            elif src.is_dir():
                if dst.exists():
                    shutil.rmtree(dst)
                gen = process_theme_dir(src, dst, src_wh, dst_wh, **kw)
            else:
                self._log_write("ERROR: Input must be a .zip file or directory.")
                return

            for done, total in gen:
                pct = int(done / total * 100) if total else 0
                self._set_progress(pct)
                self._set_status(f"Processing…  {done}/{total}")

            self._set_progress(100)
            self._set_status("Done ✓")

        except Exception:
            self._log_write("ERROR:\n" + traceback.format_exc())
            self._set_status("Failed ✗")
        finally:
            self._running = False
            self.after(0, lambda: self._btn.config(
                state="normal", text="⚙  Convert"))


def main():
    app = App()
    try:
        if CONFIG_PATH.exists():
            app._settings.load_from(_load_config())
    except Exception:
        pass
    app.mainloop()


if __name__ == "__main__":
    main()
