#!/usr/bin/env python3
"""
Batch WPS screenshot runner.
Captures while-playing-screen for every theme .cfg in simdisk/themes/.
Saves to wps_screenshots/<theme_name>.png
Writes a log to wps_screenshots/batch.log
"""
import sys, time, warnings
from pathlib import Path

warnings.filterwarnings("ignore")
import sim_control as sc

THEME_DIR = sc.SIM_WORKDIR / "simdisk" / ".rockbox" / "themes"
OUT_DIR   = Path("/home/daksh/Git Projects/RB-theme-convertor/wps_screenshots")
LOG_FILE  = OUT_DIR / "batch.log"

OUT_DIR.mkdir(parents=True, exist_ok=True)

cfgs = sorted(THEME_DIR.glob("*.cfg"))
total = len(cfgs)
print(f"Found {total} themes. Saving to {OUT_DIR}")
print(f"Estimated time: ~{total * 9 // 60} min")

done = skipped = failed = 0
t0 = time.time()

with LOG_FILE.open("w") as log:
    log.write(f"batch started — {total} themes\n")
    log.flush()

    for i, cfg in enumerate(cfgs):
        name = cfg.stem
        out  = OUT_DIR / f"{name}.png"

        if out.exists():
            skipped += 1
            continue

        elapsed = time.time() - t0
        remaining = (elapsed / max(done, 1)) * (total - i) if done else 0
        print(f"[{i+1}/{total}] {name}  (done={done} fail={failed} ~{remaining/60:.1f}min left)", flush=True)

        try:
            win = sc.apply_theme_cfg(cfg)
            sc.screenshot(win, str(out))
            done += 1
            log.write(f"OK  {name}\n")
        except Exception as e:
            failed += 1
            log.write(f"ERR {name}: {e}\n")
            # try to get a screenshot anyway
            try:
                w = sc.find_window(timeout=3)
                if w:
                    sc.screenshot(w, str(out))
            except Exception:
                pass

        log.flush()

elapsed = time.time() - t0
print(f"\nDone. {done} ok, {skipped} skipped, {failed} errors in {elapsed/60:.1f} min")
with LOG_FILE.open("a") as log:
    log.write(f"\nDone: {done} ok, {skipped} skipped, {failed} errors in {elapsed/60:.1f}min\n")
