#!/usr/bin/env python3
"""
Rockbox simulator controller — ydotool + X11/XWayland edition.

Launches or attaches to rockboxui, sends key events via ydotool (kernel-level
uinput injection), and captures screenshots using the X11 ZPixmap protocol
(works under XWayland on KDE/Plasma).

Key mappings (iPod 6G / Y1):
  up / scroll_back   → Up arrow
  down / scroll_fwd  → Down arrow
  select / enter     → Return
  menu / back        → Escape
  left               → Left arrow
  right              → Right arrow
  play / pause       → Space

Usage:
  python3 sim_control.py                        # interactive REPL
  python3 sim_control.py screenshot [out.png]
  python3 sim_control.py key up up select
  python3 sim_control.py nav "down down select"
  python3 sim_control.py browse_themes [COUNT] [OUT_DIR]
  python3 sim_control.py start                  # launch simulator (X11)
  python3 sim_control.py stop                   # kill simulator

REPL commands:
  <key> [key...]       press keys (e.g. "down down select")
  shot [file.png]      take screenshot
  sleep <secs>         wait
  themes [N] [dir]     screenshot N themes from current position
  goto_themes          navigate to Settings → Theme Settings → Browse Themes
  start                launch simulator
  stop                 kill simulator
  q / quit             exit
"""

import os, sys, time, subprocess, signal, argparse, warnings
from pathlib import Path

import Xlib.display
import Xlib.X
import Xlib.XK
import Xlib.protocol.event
from PIL import Image

os.environ.setdefault("DISPLAY", ":0")
with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    import pyautogui
pyautogui.PAUSE = 0      # no auto-sleep between pyautogui calls
pyautogui.FAILSAFE = False

# ── configuration ─────────────────────────────────────────────────────────────

SIM_BINARY   = Path(os.environ.get("ROCKBOX_SIM_BINARY", Path.home() / "rockbox-y1-sim" / "build-sim" / "rockboxui"))
SIM_WORKDIR  = SIM_BINARY.parent
DISPLAY_NAME = ":0"
WINDOW_NAME  = "iPod 6G"   # window title the simulator creates

# X11 display — force X11 so XWayland handles it (visible to Xlib)
_DISPLAY_ENV = {
    **os.environ,
    "DISPLAY":        DISPLAY_NAME,
    "SDL_VIDEODRIVER": "x11",
    "WAYLAND_DISPLAY": "",
}

# Mouse button positions from uisimulator/buttonmap/ipod.c (IPOD_6G section).
# These are raw SDL window coordinates — { x, y, radius } — used as-is in our
# 480×824 window since SDL reports mouse events in window-relative pixels.
# Clicking requires a 300ms hold (mouseDown/mouseUp) so SDL sees press+release.
_BTN = {
    "scroll_fwd":  (245, 375, 35),   # KP_2  → BUTTON_SCROLL_FWD
    "scroll_back": (100, 375, 35),   # KP_8  → BUTTON_SCROLL_BACK
    "select":      (175, 432, 45),   # KP_5  → BUTTON_SELECT
    "menu":        (175, 350, 34),   # KP_.  → BUTTON_MENU
    "play":        (175, 539, 41),   # KP_+  → BUTTON_PLAY
    "left":        ( 75, 432, 38),   # KP_4  → BUTTON_LEFT
    "right":       (275, 432, 39),   # KP_6  → BUTTON_RIGHT
}
# Aliases
_BTN["up"]     = _BTN["scroll_back"]
_BTN["down"]   = _BTN["scroll_fwd"]
_BTN["enter"]  = _BTN["select"]
_BTN["back"]   = _BTN["menu"]
_BTN["pause"]  = _BTN["play"]

KEY_MAP = {k: k for k in _BTN}   # kept for REPL help text

# ── X11 connection (lazy) ─────────────────────────────────────────────────────

_display = None
_root    = None

def _disp():
    global _display, _root
    if _display is None:
        _display = Xlib.display.Display(DISPLAY_NAME)
        _root    = _display.screen().root
    return _display, _root


# ── window helpers ────────────────────────────────────────────────────────────

def find_window(name=WINDOW_NAME, timeout=0):
    """
    Find the simulator window by title.
    If timeout > 0, poll for up to that many seconds (useful after launch).
    """
    deadline = time.time() + timeout
    while True:
        d, root = _disp()
        win = _search(root, name.lower())
        if win:
            return win
        if time.time() >= deadline:
            return None
        time.sleep(0.3)


def _search(win, fragment):
    try:
        wname = (win.get_wm_name() or "").lower()
        if fragment in wname:
            return win
    except Exception:
        pass
    try:
        for child in win.query_tree().children:
            result = _search(child, fragment)
            if result:
                return result
    except Exception:
        pass
    return None


# ── simulator process ─────────────────────────────────────────────────────────

_sim_proc = None   # subprocess.Popen if WE started it


def start_simulator(log_file=None):
    """Launch rockboxui under X11/XWayland. Returns the Popen object."""
    global _sim_proc

    if find_window(timeout=0):
        print("Simulator already running.")
        return None

    log = open(log_file, "w") if log_file else subprocess.DEVNULL
    _sim_proc = subprocess.Popen(
        [str(SIM_BINARY)],
        cwd=str(SIM_WORKDIR),
        env=_DISPLAY_ENV,
        stdout=log,
        stderr=log,
    )
    print(f"Launched rockboxui (pid {_sim_proc.pid}), waiting for window…")
    win = find_window(timeout=10)
    if win is None:
        print("WARNING: window did not appear within 10 s", file=sys.stderr)
    else:
        print(f"Window found: {win.get_wm_name()!r}")
        focus_window(win)   # grab focus immediately so no key events queue up
    return _sim_proc


def stop_simulator():
    """Kill the simulator (ours or any running instance)."""
    global _sim_proc
    if _sim_proc and _sim_proc.poll() is None:
        _sim_proc.send_signal(signal.SIGTERM)
        try:
            _sim_proc.wait(timeout=3)
        except subprocess.TimeoutExpired:
            _sim_proc.kill()
        _sim_proc = None
        print("Simulator stopped.")
        return
    # Fall back to pkill (use -x = exact process name, not -f which matches argv strings)
    r = subprocess.run(["pkill", "-x", "rockboxui"], capture_output=True)
    if r.returncode == 0:
        print("Simulator stopped (pkill).")
    else:
        print("No running simulator found.")


# ── input ─────────────────────────────────────────────────────────────────────

def focus_window(win):
    """Raise the simulator window (no longer strictly needed for mouse input)."""
    d, root = _disp()
    win.raise_window()
    d.flush()


def _win_abs(win):
    """Return the absolute (x, y) screen position of the simulator window."""
    d, root = _disp()
    coords = win.translate_coords(root, 0, 0)
    return -coords.x, -coords.y


def send_key(win, key_name, delay_ms=80, hold_ms=300):
    """Click the iPod button for key_name using mouse (works under XWayland)."""
    btn = _BTN.get(key_name)
    if btn is None:
        print(f"Unknown key: {key_name!r}", file=sys.stderr)
        return
    bx, by, _ = btn
    abs_x, abs_y = _win_abs(win)
    ax, ay = abs_x + bx, abs_y + by
    pyautogui.mouseDown(ax, ay)
    time.sleep(hold_ms / 1000)
    pyautogui.mouseUp(ax, ay)
    time.sleep(delay_ms / 1000)


def press(keys, delay_ms=120, pause_after=0.3, win=None):
    """
    Press one or more named keys.  keys may be a string like "up down select"
    or a list.  Raises RuntimeError if the window cannot be found.
    """
    if win is None:
        win = find_window()
    if win is None:
        raise RuntimeError(f"Simulator window '{WINDOW_NAME}' not found. Is it running?")

    if isinstance(keys, str):
        keys = keys.split()

    for k in keys:
        k = k.lower().strip()
        keysym = KEY_MAP.get(k)
        if keysym is None:
            print(f"Unknown key: {k!r}  (known: {', '.join(KEY_MAP)})", file=sys.stderr)
            continue
        send_key(win, keysym, delay_ms)

    if pause_after:
        time.sleep(pause_after)


def navigate(command_string, delay_ms=120, win=None):
    press(command_string, delay_ms=delay_ms, win=win)


# ── screenshots ───────────────────────────────────────────────────────────────

def screenshot(win=None, output=None):
    """Capture the simulator window as a PIL Image. Saves to output if given."""
    if win is None:
        win = find_window()
    if win is None:
        raise RuntimeError(f"Simulator window '{WINDOW_NAME}' not found.")

    geom = win.get_geometry()
    raw  = win.get_image(0, 0, geom.width, geom.height,
                         Xlib.X.ZPixmap, 0xFFFFFFFF)
    img = Image.frombuffer(
        "RGBX",
        (geom.width, geom.height),
        raw.data,
        "raw", "BGRX", 0, 1,
    ).convert("RGB")

    if output:
        Path(output).parent.mkdir(parents=True, exist_ok=True)
        img.save(output)
        print(f"Screenshot → {output}")

    return img


# ── high-level navigation ─────────────────────────────────────────────────────

def apply_theme_cfg(cfg_path):
    """
    Apply a theme .cfg file to the simulator's config.cfg and return
    to the WPS with music playing so the WPS can be screenshotted.

    Workflow:
      1. Kill existing simulator
      2. Merge theme cfg settings into config.cfg (preserving resume state)
      3. Relaunch simulator
      4. Press Play to resume last track → WPS appears
      5. Return the window handle

    cfg_path: Path or str to a .cfg file inside the simdisk themes directory
    """
    cfg_path = Path(cfg_path)
    config_path = SIM_WORKDIR / "simdisk" / ".rockbox" / "config.cfg"

    # Parse the theme cfg
    theme_settings = {}
    try:
        text = cfg_path.read_text(encoding="utf-8", errors="replace")
    except Exception as e:
        raise RuntimeError(f"Cannot read {cfg_path}: {e}")

    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        key, _, val = line.partition(":")
        theme_settings[key.strip().lower()] = (key.strip(), val.strip())

    # Kill existing simulator and wait for its config write to finish
    stop_simulator()
    deadline = time.time() + 6
    while time.time() < deadline:
        r = subprocess.run(["pgrep", "-x", "rockboxui"], capture_output=True)
        if r.returncode != 0:
            break
        time.sleep(0.15)
    time.sleep(0.4)

    # Reset playback state so Resume Playback always works.
    # IDX/CRC identify the track (Farebi by Chaar Diwaari & Raftaar).
    # ELA/OFF seek to 30s into the track; the track is 3:54 so it won't
    # finish during the ~8s the sim runs per theme.
    _RESUME_OVERRIDES = {
        "IDX": "0",
        "CRC": "-1409602723",
        "ELA": "30000",
        "OFF": "3341250",
    }
    resume_cfg = SIM_WORKDIR / "simdisk" / ".rockbox" / ".resume.cfg"
    if resume_cfg.exists():
        lines = []
        applied = set()
        for rline in resume_cfg.read_text().splitlines():
            key = rline.split(":")[0].strip() if ":" in rline else None
            if key and key in _RESUME_OVERRIDES:
                lines.append(f"{key}: {_RESUME_OVERRIDES[key]}")
                applied.add(key)
            else:
                lines.append(rline)
        # Add any missing keys
        for key, val in _RESUME_OVERRIDES.items():
            if key not in applied:
                lines.append(f"{key}: {val}")
        resume_cfg.write_text("\n".join(lines) + "\n")

    # Preserve resume state keys from the existing config
    resume_keys = {}
    if config_path.exists():
        for line in config_path.read_text(errors="replace").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or ":" not in line:
                continue
            k, _, v = line.partition(":")
            k = k.strip().lower()
            if k in ("resume", "resume_index", "volume", "pitch", "speed",
                     "shuffle", "repeat", "playlist_shuffle"):
                resume_keys[k] = (k, v.strip())

    # Build merged config: theme settings + preserved resume state
    # Keys that control visual appearance (theme overrides these)
    THEME_KEYS = {
        "wps", "sbs", "fms", "font", "backdrop", "iconset", "viewers iconset",
        "show icons", "statusbar", "scrollbar", "scrollbar width",
        "foreground color", "background color", "line selector start color",
        "line selector end color", "line selector text color",
        "selector type", "list padding", "filetype colours", "ui viewport",
    }

    def _fix_path(v):
        """Rewrite /sdcard/.rockbox/ → /.rockbox/ so the sim can find files."""
        return v.replace("/sdcard/.rockbox/", "/.rockbox/")

    merged = {}
    # Start with theme settings, normalising storage paths
    for k, (orig_k, v) in theme_settings.items():
        merged[k] = f"{orig_k}: {_fix_path(v)}"
    # Restore resume/playback keys (don't let theme override these)
    for k, (orig_k, v) in resume_keys.items():
        merged[k] = f"{orig_k}: {v}"

    import os
    tmp = config_path.with_suffix(".cfg.tmp")
    tmp.write_text("\n".join(merged.values()) + "\n")
    os.replace(tmp, config_path)

    # Launch simulator
    start_simulator(log_file="/tmp/sim_output.txt")
    win = find_window(timeout=10)
    if win is None:
        raise RuntimeError("Simulator window did not appear.")
    time.sleep(1.2)   # let UI fully render; cursor starts on "Files"

    focus_window(win)
    time.sleep(0.3)

    # Navigate: Files → Music/ → Farebi - Single/ → Farebi.flac → play
    press("select", win=win, delay_ms=80, pause_after=1.5)  # enter Files → cursor on Music/
    press("select", win=win, delay_ms=80, pause_after=1.2)  # enter Music/ → first album
    press("down",   win=win, delay_ms=80, pause_after=0.6)  # → Farebi - Single
    press("select", win=win, delay_ms=80, pause_after=0.8)  # enter Farebi - Single/
    press("select", win=win, delay_ms=80, pause_after=5.0)  # play → WPS appears

    return win


def wps_screenshot(cfg_path, output=None, win=None):
    """
    Apply a theme and take a WPS screenshot.
    If win is None (or restart=True), restarts the simulator.
    Returns PIL Image.
    """
    win = apply_theme_cfg(cfg_path)
    img = screenshot(win, output=output)
    return img


def screenshot_all_themes(theme_dir=None, out_dir="wps_screenshots",
                          pattern="*.cfg", limit=None):
    """
    Screenshot the WPS for every theme .cfg found in theme_dir.
    Saves images to out_dir/<theme_name>.png.
    """
    if theme_dir is None:
        theme_dir = SIM_WORKDIR / "simdisk" / ".rockbox" / "themes"
    theme_dir = Path(theme_dir)
    out_dir   = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    cfgs = sorted(theme_dir.glob(pattern))
    if limit:
        cfgs = cfgs[:limit]

    print(f"Found {len(cfgs)} themes in {theme_dir}")
    results = []
    for i, cfg in enumerate(cfgs):
        name = cfg.stem
        out  = out_dir / f"{name}.png"
        print(f"[{i+1}/{len(cfgs)}] {name}", end="  ", flush=True)
        try:
            wps_screenshot(cfg, output=str(out))
            results.append((name, str(out), None))
        except Exception as e:
            print(f"ERROR: {e}")
            results.append((name, None, str(e)))
    return results


def go_to_theme_browser(win=None, restart=True):
    """
    Navigate to Settings → Theme Settings → Browse Themes.

    By default (restart=True) kills the current simulator, resets config.cfg
    to iris-morning, and relaunches so we always start from the main menu with
    a known state — no playback, cursor on "Files".

    With restart=False, assumes the simulator is already at the root main menu
    with the cursor on "Files" (e.g. right after a fresh start).
    """
    if restart:
        _restart_to_main_menu()
        win = find_window(timeout=10)
        if win is None:
            raise RuntimeError("Simulator window did not appear after restart.")
        time.sleep(1.0)   # let the UI fully render
    elif win is None:
        win = find_window()

    # Main menu on startup: cursor is on "Files" (item 0).
    # Order: Files | Database | Resume Playback | Settings | …
    # Down × 3 moves from Files to Settings, then Select enters it.
    press("down down down select", win=win, pause_after=0.7)
    # Settings → Theme Settings is the first item → Select
    press("select", win=win, pause_after=0.7)
    # Theme Settings → Browse Themes is the first item → Select
    press("select", win=win, pause_after=1.2)

    return win


_IRIS_MORNING_CFG = (
    "wps: /.rockbox/wps/iris-morning.wps\n"
    "sbs: /.rockbox/wps/iris-morning.sbs\n"
    "fms: -\n"
    "font: /.rockbox/fonts/16-Inter-Medium.fnt\n"
    "backdrop: -\n"
    "iconset: /.rockbox/icons/iris-blank.bmp\n"
    "viewers iconset: /.rockbox/icons/iris-blank.bmp\n"
    "show icons: on\n"
    "statusbar: top\n"
    "scrollbar: off\n"
    "foreground color: 585460\n"
    "background color: f0f0e8\n"
    "selector type: bar (gradient)\n"
    "line selector start color: 887c90\n"
    "line selector end color: 887c90\n"
    "line selector text color: f8f8f0\n"
    "list padding: 0\n"
)


def _restart_to_main_menu():
    """Kill any running simulator, reset config to iris-morning, relaunch."""
    config_path = SIM_WORKDIR / "simdisk" / ".rockbox" / "config.cfg"

    # Kill and wait for full exit (the sim writes config.cfg on SIGTERM shutdown)
    stop_simulator()
    deadline = time.time() + 6
    while time.time() < deadline:
        r = subprocess.run(["pgrep", "-x", "rockboxui"], capture_output=True)
        if r.returncode != 0:
            break
        time.sleep(0.15)
    time.sleep(0.5)   # let the filesystem write flush

    # Write iris-morning config; use os.replace for atomicity so the sim
    # cannot partially read a half-written file
    import os
    tmp = config_path.with_suffix(".cfg.tmp")
    tmp.write_text(_IRIS_MORNING_CFG)
    os.replace(tmp, config_path)

    start_simulator(log_file="/tmp/sim_output.txt")


def screenshot_themes(out_dir="theme_screenshots", count=20, win=None):
    """
    From the Browse Themes list, apply and screenshot each theme in turn.
    Call go_to_theme_browser() before this.
    """
    if win is None:
        win = find_window()
    Path(out_dir).mkdir(parents=True, exist_ok=True)

    for i in range(count):
        # Apply theme
        press("select", win=win, pause_after=1.8)
        screenshot(win, output=f"{out_dir}/theme_{i:03d}.png")
        print(f"[{i+1}/{count}] captured")
        # Back to list, next item
        press("menu down", win=win, pause_after=0.5)

    print(f"Done. {count} screenshots in '{out_dir}/'")


# ── REPL ─────────────────────────────────────────────────────────────────────

def repl():
    win = find_window()
    if win is None:
        print("Simulator not running. Type 'start' to launch it.")
    else:
        print(f"Attached to: {win.get_wm_name()!r}")
    print(f"Keys: {', '.join(KEY_MAP)}")
    print("Commands: <key>... | shot [file] | sleep <s> | themes [N] [dir] |")
    print("          goto_themes | start | stop | q")
    print()

    shot_idx = 0
    while True:
        try:
            line = input("sim> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if not line:
            continue
        if line in ("q", "quit", "exit"):
            break

        parts = line.split()
        cmd   = parts[0].lower()

        try:
            if cmd in ("shot", "screenshot", "ss"):
                out = parts[1] if len(parts) > 1 else f"shot_{shot_idx:03d}.png"
                screenshot(win, output=out)
                shot_idx += 1

            elif cmd == "sleep":
                time.sleep(float(parts[1]) if len(parts) > 1 else 1.0)

            elif cmd == "themes":
                n   = int(parts[1]) if len(parts) > 1 else 10
                d   = parts[2]      if len(parts) > 2 else "theme_screenshots"
                screenshot_themes(d, n, win)

            elif cmd == "goto_themes":
                go_to_theme_browser(win)

            elif cmd == "start":
                start_simulator()
                win = find_window()

            elif cmd == "stop":
                stop_simulator()
                win = None

            else:
                if win is None:
                    win = find_window()
                press(line, win=win)

        except RuntimeError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")


# ── CLI ───────────────────────────────────────────────────────────────────────

def main():
    if len(sys.argv) < 2:
        repl()
        return

    cmd = sys.argv[1].lower()

    if cmd == "start":
        start_simulator(log_file="/tmp/sim_output.txt")

    elif cmd == "stop":
        stop_simulator()

    elif cmd == "screenshot":
        out = sys.argv[2] if len(sys.argv) > 2 else "screenshot.png"
        screenshot(output=out)

    elif cmd == "key":
        args  = sys.argv[2:]
        delay = 120
        if "--delay" in args:
            idx   = args.index("--delay")
            delay = int(args[idx + 1])
            args  = args[:idx] + args[idx + 2:]
        press(args, delay_ms=delay)

    elif cmd == "nav":
        navigate(" ".join(sys.argv[2:]))

    elif cmd == "browse_themes":
        win = find_window()
        if win is None:
            print("Simulator not running.", file=sys.stderr)
            sys.exit(1)
        go_to_theme_browser(win)
        count   = int(sys.argv[2]) if len(sys.argv) > 2 else 20
        out_dir = sys.argv[3]      if len(sys.argv) > 3 else "theme_screenshots"
        screenshot_themes(out_dir, count, win)

    elif cmd == "repl":
        repl()

    else:
        print(__doc__)
        sys.exit(1)


if __name__ == "__main__":
    main()
