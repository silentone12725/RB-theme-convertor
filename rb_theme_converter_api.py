#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Rockbox Theme Converter — FastAPI Server
----------------------------------------
Upload a theme ZIP → get a converted ZIP back.

Requirements:
    pip install fastapi uvicorn python-multipart Pillow

Run:
    uvicorn rb_theme_converter_api:app --host 0.0.0.0 --port 8000
    uvicorn rb_theme_converter_api:app --host 0.0.0.0 --port 8000 --reload  # dev

Endpoints:
    GET  /               — health check + API docs link
    GET  /docs           — Swagger UI
    POST /convert        — convert a theme ZIP (multipart form)
    GET  /presets        — list resolution presets
    GET  /cfg-defaults   — list CFG default keys
"""

from __future__ import annotations

import asyncio
import re, shutil, zipfile, struct, tempfile, traceback, threading, time
from pathlib import Path
from typing import Optional
from PIL import Image

import uvicorn
from fastapi import FastAPI, File, Form, UploadFile, HTTPException
from fastapi.responses import FileResponse, JSONResponse, HTMLResponse, PlainTextResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

# ══════════════════════════════════════════════════════════════════════════════
# ENGINE  (identical to GUI engine — kept in sync manually or shared via import)
# ══════════════════════════════════════════════════════════════════════════════

DEFAULT_SRC           = (320, 240)
DEFAULT_DST           = (480, 360)
SKIN_EXTENSIONS       = {".wps", ".rwps", ".sbs", ".rsbs", ".fms", ".rfms"}
IMAGE_EXTENSIONS      = {".bmp", ".png"}
DEFAULT_ROCKBOX_PREFIX = "/sdcard"
DEFAULT_ICON_MAX_PX   = 32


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


def safe_download_filename(name: str) -> str:
    return "".join(ch if ord(ch) < 256 else "_" for ch in name)


def safe_header_value(value: str) -> str:
    return value.encode("latin-1", "replace").decode("latin-1")


def apply_font_remap_to_skin(text, remap):
    if not remap:
        return text
    def repl_fl(m):
        new_fname = remap.get(m.group(2).strip().lower(), m.group(2).strip())
        return f"%Fl({m.group(1)},{new_fname})"
    return re.sub(r"%Fl\((\d+),([^)]+)\)", repl_fl, text)


def fix_rockbox_path(val, rockbox_prefix):
    v = val.strip()
    if not v or v == '-':
        return v
    target = rockbox_prefix.rstrip('/') + '/'
    if v.startswith(target + '.rockbox/'):
        return v
    m = re.search(r'(\.rockbox/.+)', v)
    return (target + m.group(1)) if m else v


REQUIRED_CFG_KEYS = [
    ('wps', None), ('sbs', '-'), ('fms', '-'), ('font', None),
    ('backdrop', '-'), ('iconset', '-'), ('viewers iconset', '-'),
    ('show icons', 'off'), ('statusbar', 'off'), ('scrollbar', 'off'),
    ('ui viewport', '-'), ('foreground color', 'FFFFFF'),
    ('background color', '000000'), ('selector type', 'bar (inverse)'),
    ('list padding', '0'), ('filetype colours', '-'),
]


def convert_cfg_file(src, dst, src_wh, dst_wh, font_remap, rockbox_prefix,
                     cfg_key_overrides=None):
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
    active_keys = cfg_key_overrides or REQUIRED_CFG_KEYS
    for req_key, fallback in active_keys:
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
    for req_key, _ in active_keys:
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


def convert_image(src, dst, frame_count, sx, sy,
                  icon_max_px=DEFAULT_ICON_MAX_PX, img_filter="LANCZOS"):
    img = Image.open(src)
    orig_w, orig_h = img.size
    new_w = round(orig_w * sx)
    if frame_count > 1:
        frame_h_new = round((orig_h / frame_count) * sy)
        new_h       = frame_h_new * frame_count
    else:
        new_h = round(orig_h * sy)
    is_icon  = (orig_w <= icon_max_px or orig_h <= icon_max_px)
    filter_map = {
        "LANCZOS":  Image.LANCZOS,
        "NEAREST":  Image.NEAREST,
        "BILINEAR": Image.BILINEAR,
        "BICUBIC":  Image.BICUBIC,
    }
    resample = Image.NEAREST if is_icon else filter_map.get(img_filter, Image.LANCZOS)
    if img.mode == "P":
        out = img.convert("RGBA").resize((new_w, new_h), resample) \
                 .quantize(colors=256, method=Image.Quantize.FASTOCTREE)
    else:
        out = img.resize((new_w, new_h), resample)
    dst.parent.mkdir(parents=True, exist_ok=True)
    fmt = "BMP" if src.suffix.lower() == ".bmp" else "PNG"
    out.save(dst, format=fmt)
    note = f" ({frame_count}f×{new_h//frame_count}px)" if frame_count > 1 else ""
    return f"[img ] {src.name:38s} {orig_w}×{orig_h} → {new_w}×{new_h}{note}"


def process_theme_dir(src_dir, dst_dir, src_wh, dst_wh,
                      extra_font_dir=None,
                      rockbox_prefix=DEFAULT_ROCKBOX_PREFIX,
                      icon_max_px=DEFAULT_ICON_MAX_PX,
                      img_filter="LANCZOS",
                      cfg_key_overrides=None,
                      log=print):
    scale_fn, sx, sy = make_scaler(src_wh, dst_wh)
    patterns         = build_patterns(scale_fn)
    log(f"Scale  : {sx:.4f} × {sy:.4f}")

    dst_font_dir = extra_font_dir or (dst_dir / ".rockbox" / "fonts")
    src_font_dir = src_dir / ".rockbox" / "fonts"
    if not src_font_dir.is_dir():
        src_font_dir = src_dir / "fonts"

    font_remap   = build_font_remap(src_font_dir, dst_font_dir, sy)
    if font_remap:
        log(f"Font remaps ({len(font_remap)}):")
        for old, new in sorted(font_remap.items()):
            log(f"  {old}  →  {new}")

    frame_counts = extract_frame_counts(src_dir)

    for src_file in sorted(src_dir.rglob("*")):
        if not src_file.is_file():
            continue
        rel      = src_file.relative_to(src_dir)
        dst_file = dst_dir / rel
        ext      = src_file.suffix.lower()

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
                             font_remap, rockbox_prefix, cfg_key_overrides)
            log(f"[cfg ] {src_file.name}")

        elif ext in IMAGE_EXTENSIONS:
            frames = frame_counts.get(src_file.name.lower(), 1)
            log(convert_image(src_file, dst_file, frames, sx, sy,
                              icon_max_px, img_filter))

        else:
            dst_file.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src_file, dst_file)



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
                    has_touchscreen: bool = False) -> list:
    try:
        return validate_theme_dir(theme_dir, dst_wh, has_touchscreen)
    except Exception:
        return []


# ══════════════════════════════════════════════════════════════════════════════
# FastAPI app
# ══════════════════════════════════════════════════════════════════════════════

app = FastAPI(
    title="Rockbox Theme Converter API",
    description=(
        "Upload a Rockbox theme ZIP and get back a resolution-scaled ZIP.\n\n"
        "Default conversion: **320×240 → 480×360** (Innoyassis Y1 360p).\n\n"
        "All conversion parameters are configurable via form fields."
    ),
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

RESOLUTION_PRESETS = {
    "240p": (320, 240),
    "360p": (480, 360),
    "480p": (640, 480),
}


# Serve bundled frontend HTML if it exists next to this script
_FRONTEND = Path(__file__).parent / "rb_converter_frontend.html"
_WATCHED_FILES = [Path(__file__), _FRONTEND]
_WATCH_VERSION = 0
_WATCH_LOCK = threading.Lock()
_WATCH_STATE = {}


def _snapshot_watch_state() -> dict[str, tuple[int, int]]:
    state = {}
    for path in _WATCHED_FILES:
        try:
            stat = path.stat()
        except FileNotFoundError:
            state[str(path)] = (-1, -1)
        else:
            state[str(path)] = (int(stat.st_mtime_ns), int(stat.st_size))
    return state


def _watch_files_loop() -> None:
    global _WATCH_VERSION, _WATCH_STATE
    _WATCH_STATE = _snapshot_watch_state()
    while True:
        time.sleep(1.0)
        current = _snapshot_watch_state()
        if current != _WATCH_STATE:
            _WATCH_STATE = current
            with _WATCH_LOCK:
                _WATCH_VERSION += 1


threading.Thread(target=_watch_files_loop, daemon=True).start()

@app.get("/ui", response_class=HTMLResponse, include_in_schema=False)
def frontend():
    """Serve the web UI (place rb_converter_frontend.html alongside this file)."""
    if _FRONTEND.exists():
        return HTMLResponse(_FRONTEND.read_text(encoding="utf-8"))
    return HTMLResponse(
        "<h2 style='font-family:monospace;padding:40px'>"
        "Frontend not found — place <code>rb_converter_frontend.html</code> "
        "in the same directory as this server file."
        "</h2>", status_code=404)


@app.get("/watch", include_in_schema=False)
async def watch_changes():
    last_seen = _WATCH_VERSION
    while True:
        with _WATCH_LOCK:
            current = _WATCH_VERSION
        if current != last_seen:
            return PlainTextResponse("reload")
        await asyncio.sleep(1.0)


@app.get("/", summary="Health check")
def root():
    return {
        "status": "ok",
        "service": "Rockbox Theme Converter",
        "ui":      "/ui",
        "docs":    "/docs",
        "convert": "POST /convert",
    }




@app.post("/validate", summary="Validate a theme ZIP for compatibility")
async def validate_theme_endpoint(
    theme: UploadFile = File(..., description="Rockbox theme ZIP to validate"),
    dst_w: int  = Form(480,   description="Target screen width"),
    dst_h: int  = Form(360,   description="Target screen height"),
    has_touchscreen: bool = Form(False,
        description="True if target has touchscreen — enables touch region %T validation"),
):
    """
    Check a theme ZIP for errors (viewport overflow, missing images, bad frame
    counts, CFG path issues) without converting it.
    Pass has_touchscreen=False for click-wheel devices like the Innioasis Y1.
    """
    tmp_base = Path(tempfile.mkdtemp(prefix="rb_val_"))
    try:
        src_zip = tmp_base / "input.zip"
        src_zip.write_bytes(await theme.read())
        extract_dir = tmp_base / "theme"
        extract_dir.mkdir()
        with zipfile.ZipFile(src_zip) as z:
            z.extractall(extract_dir)
        issues   = _run_validation(extract_dir, (dst_w, dst_h), has_touchscreen)
        errors   = [i for i in issues if i["level"] == "error"]
        warnings = [i for i in issues if i["level"] == "warning"]
        infos    = [i for i in issues if i["level"] == "info"]
        return JSONResponse({
            "valid":    len(errors) == 0,
            "summary":  f"{len(errors)} error(s), {len(warnings)} warning(s), {len(infos)} note(s)",
            "errors":   errors, "warnings": warnings, "infos": infos,
        })
    except Exception:
        raise HTTPException(500, f"Validation failed:\n{traceback.format_exc()}")
    finally:
        shutil.rmtree(tmp_base, ignore_errors=True)

@app.get("/presets", summary="List resolution presets")
def get_presets():
    return {
        "presets": [
            {"name": k, "width": v[0], "height": v[1]}
            for k, v in RESOLUTION_PRESETS.items()
        ],
        "note": "Use preset names or explicit src_w/src_h, dst_w/dst_h in /convert"
    }


@app.get("/cfg-defaults", summary="List CFG default keys and values")
def get_cfg_defaults():
    return {
        "required_cfg_keys": [
            {"key": k, "default": v} for k, v in REQUIRED_CFG_KEYS
        ]
    }


@app.post("/convert", summary="Convert a theme ZIP")
async def convert_theme(
    theme: UploadFile = File(..., description="Rockbox theme ZIP file"),

    # Resolution
    src_preset: Optional[str] = Form(None,
        description="Source resolution preset: '240p', '360p', '480p'"),
    src_w: Optional[int] = Form(None, description="Source width (overrides preset)"),
    src_h: Optional[int] = Form(None, description="Source height (overrides preset)"),
    dst_preset: Optional[str] = Form("360p",
        description="Target resolution preset: '240p', '360p', '480p'"),
    dst_w: Optional[int] = Form(None, description="Target width (overrides preset)"),
    dst_h: Optional[int] = Form(None, description="Target height (overrides preset)"),

    # CFG / path settings
    rockbox_prefix: str = Form("/sdcard",
        description="SD card path prefix written into CFG files (e.g. /sdcard, /mnt/sd)"),
    output_suffix: str = Form("_360p",
        description="Suffix appended to the output ZIP filename"),

    # Image settings
    img_filter: str = Form("LANCZOS",
        description="Resampling filter for non-icon images: LANCZOS, NEAREST, BILINEAR, BICUBIC"),
    icon_max_px: int = Form(32,
        description="Images at or below this size (px) use NEAREST filter to keep crispness"),

    # CFG key overrides
    show_icons: str    = Form("off",   description="CFG: show icons default"),
    statusbar: str     = Form("off",   description="CFG: statusbar default"),
    scrollbar: str     = Form("off",   description="CFG: scrollbar default"),
    selector_type: str = Form("bar (inverse)", description="CFG: selector type default"),
    has_touchscreen: bool = Form(False,
        description="True if target device has touchscreen — enables %T touch region validation"),
    foreground_color: str = Form("FFFFFF", description="CFG: foreground color (hex)"),
    background_color: str = Form("000000", description="CFG: background color (hex)"),
):
    # ── Validate file ─────────────────────────────────────────────────────────
    if not theme.filename.lower().endswith(".zip"):
        raise HTTPException(400, "Only .zip theme files are supported")

    # ── Resolve resolutions ───────────────────────────────────────────────────
    def resolve(preset, w, h, label):
        if w and h:
            return (int(w), int(h))
        if preset and preset in RESOLUTION_PRESETS:
            return RESOLUTION_PRESETS[preset]
        if preset is None and label == "src":
            return DEFAULT_SRC
        raise HTTPException(400,
            f"Invalid {label} resolution. Use a preset ({list(RESOLUTION_PRESETS)}) "
            f"or provide {label}_w and {label}_h.")

    src_wh = resolve(src_preset, src_w, src_h, "src")
    dst_wh = resolve(dst_preset, dst_w, dst_h, "dst")

    if src_wh == dst_wh:
        raise HTTPException(400, "Source and target resolutions are identical")

    # ── Validate filter ───────────────────────────────────────────────────────
    valid_filters = {"LANCZOS", "NEAREST", "BILINEAR", "BICUBIC"}
    if img_filter.upper() not in valid_filters:
        raise HTTPException(400, f"img_filter must be one of {valid_filters}")

    # ── Build CFG key overrides ───────────────────────────────────────────────
    cfg_overrides = []
    override_map  = {
        "show icons":    show_icons,
        "statusbar":     statusbar,
        "scrollbar":     scrollbar,
        "selector type": selector_type,
        "foreground color": foreground_color.upper(),
        "background color": background_color.upper(),
    }
    for key, default in REQUIRED_CFG_KEYS:
        cfg_overrides.append((key, override_map.get(key, default)))

    # ── Run conversion in temp dir ────────────────────────────────────────────
    log_lines = []
    tmp_base  = Path(tempfile.mkdtemp(prefix="rb_api_"))

    try:
        # Save upload
        src_zip  = tmp_base / "input.zip"
        src_zip.write_bytes(await theme.read())

        # Extract
        tmp_src = tmp_base / "src"
        tmp_dst = tmp_base / "dst"
        tmp_src.mkdir(); tmp_dst.mkdir()
        with zipfile.ZipFile(src_zip, "r") as z:
            z.extractall(tmp_src)

        # Convert
        process_theme_dir(
            tmp_src, tmp_dst, src_wh, dst_wh,
            extra_font_dir    = None,
            rockbox_prefix    = rockbox_prefix,
            icon_max_px       = icon_max_px,
            img_filter        = img_filter.upper(),
            cfg_key_overrides = cfg_overrides,
            log               = log_lines.append,
        )

        # Repack
        stem    = Path(theme.filename).stem
        out_zip = tmp_base / f"{stem}{output_suffix}.zip"
        with zipfile.ZipFile(out_zip, "w", zipfile.ZIP_DEFLATED) as z:
            for f in sorted(tmp_dst.rglob("*")):
                if f.is_file():
                    z.write(f, f.relative_to(tmp_dst))

        # Post-conversion validation
        val_issues = _run_validation(tmp_dst, dst_wh, has_touchscreen)
        val_errors  = [i for i in val_issues if i["level"] == "error"]
        val_warnings = [i for i in val_issues if i["level"] == "warning"]
        val_log: list[str] = []
        _format_warnings(val_issues, val_log.append)

        # Return the zip file — temp dir cleaned up after response
        return FileResponse(
            path        = str(out_zip),
            filename    = safe_download_filename(out_zip.name),
            media_type  = "application/zip",
            headers     = {
                "X-Conversion-Log":      safe_header_value("; ".join(log_lines[-20:])),
                "X-Src-Resolution":      f"{src_wh[0]}x{src_wh[1]}",
                "X-Dst-Resolution":      f"{dst_wh[0]}x{dst_wh[1]}",
                "X-Validation-Errors":   str(len(val_errors)),
                "X-Validation-Warnings": str(len(val_warnings)),
                "X-Validation-Log":      safe_header_value("; ".join(val_log[-30:])),
            },
            background  = _CleanupTask(tmp_base),
        )

    except HTTPException:
        shutil.rmtree(tmp_base, ignore_errors=True)
        raise
    except Exception:
        shutil.rmtree(tmp_base, ignore_errors=True)
        raise HTTPException(500, f"Conversion failed:\n{traceback.format_exc()}")


# ── Background cleanup ────────────────────────────────────────────────────────
from starlette.background import BackgroundTask

def _CleanupTask(path: Path) -> BackgroundTask:
    return BackgroundTask(shutil.rmtree, str(path), ignore_errors=True)


# ══════════════════════════════════════════════════════════════════════════════
# CLI entry point
# ══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Rockbox Theme Converter API")
    parser.add_argument("--host", default="0.0.0.0")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--reload", action="store_true")
    parser.add_argument("--workers", type=int, default=1)
    args = parser.parse_args()

    uvicorn.run(
        "rb_theme_converter_api:app",
        host    = args.host,
        port    = args.port,
        reload  = args.reload,
        workers = args.workers,
    )


# ══════════════════════════════════════════════════════════════════════════════
# CLI entry point
# ══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Rockbox Theme Converter API")
    parser.add_argument("--host", default="0.0.0.0")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--reload", action="store_true")
    parser.add_argument("--workers", type=int, default=1)
    args = parser.parse_args()

    uvicorn.run(
        "rb_theme_converter_api:app",
        host    = args.host,
        port    = args.port,
        reload  = args.reload,
        workers = args.workers,
    )
