#!/usr/bin/env python3
"""
Rockbox theme scraper + batch converter for the Innioasis Y1 (480×360).

Usage:
    python3 scrape_and_convert.py [--limit N] [--workers N] [--out DIR]
    python3 scrape_and_convert.py --skip-existing   # resume after interruption

Steps:
    1. Fetch https://themes.rockbox.org/index.php?allthemes (solving Anubis PoW)
    2. Collect every 320×240 theme  (same 4:3 ratio as Y1's 480×360)
    3. Download each ZIP, convert 320×240 → 480×360
    4. Validate the output
    5. Write report.json + report.html
"""

import re, sys, json, time, shutil, tempfile, traceback, argparse, hashlib, threading
import urllib.parse, zipfile, concurrent.futures
from pathlib import Path
from datetime import datetime

import requests
from bs4 import BeautifulSoup

# ── Load converter engine (no tkinter needed) ─────────────────────────────────
_gui_src    = (Path(__file__).parent / "rb_theme_converter_gui.py").read_text()
_engine_src = _gui_src.split("\nimport tkinter as tk\n")[0]
_ns: dict   = {}
exec(compile(_engine_src, "engine", "exec"), _ns)
process_zip        = _ns["process_zip"]
validate_theme_dir = _ns["validate_theme_dir"]

# ── Constants ─────────────────────────────────────────────────────────────────
SITE       = "https://themes.rockbox.org"
ALL_THEMES = f"{SITE}/index.php?allthemes"
SRC_WH     = (320, 240)
DST_WH     = (480, 360)
UA         = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126"


# ── Anubis PoW solver ─────────────────────────────────────────────────────────

def _solve_pow(data: str, difficulty: int) -> tuple[int, str]:
    """Return (nonce, hash_hex) satisfying Anubis SHA256 challenge."""
    full_bytes = difficulty // 2
    half_byte  = difficulty % 2 != 0
    target     = b"\x00" * full_bytes
    nonce      = 0
    while True:
        digest = hashlib.sha256(f"{data}{nonce}".encode()).digest()
        ok     = digest[:full_bytes] == target
        if ok and half_byte:
            ok = (digest[full_bytes] >> 4) == 0
        if ok:
            return nonce, digest.hex()
        nonce += 1


_anubis_lock = threading.Lock()   # one PoW solve at a time; cookie is shared

def _anubis_solve_and_pass(session: requests.Session, page_text: str, url: str) -> None:
    """Parse challenge from page_text, solve PoW, set cookie on session (in-place)."""
    m = re.search(r'id="anubis_challenge"[^>]*>(\{[^<]+\})', page_text)
    if not m:
        return
    cdata = json.loads(m.group(1))
    ch    = cdata["challenge"]
    data  = ch["randomData"]
    diff  = cdata["rules"]["difficulty"]
    cid   = ch["id"]

    t0              = time.time()
    nonce, hash_hex = _solve_pow(data, diff)
    elapsed_ms      = int((time.time() - t0) * 1000)

    pass_url = (
        f"{SITE}/.within.website/x/cmd/anubis/api/pass-challenge"
        f"?id={cid}&response={hash_hex}&nonce={nonce}"
        f"&redir={urllib.parse.quote(url, safe='')}"
        f"&elapsedTime={elapsed_ms}"
    )
    session.get(pass_url, timeout=15, allow_redirects=True)


def anubis_get(session: requests.Session, url: str) -> requests.Response:
    """GET url; if Anubis bot-check fires, solve PoW (with lock) and retry once."""
    r = session.get(url, timeout=30)
    if "anubis_challenge" not in r.text:
        return r

    with _anubis_lock:
        # Re-check after acquiring lock — another thread may have refreshed the cookie
        r2 = session.get(url, timeout=30)
        if "anubis_challenge" not in r2.text:
            return r2
        _anubis_solve_and_pass(session, r2.text, url)

    return session.get(url, timeout=30)


# ── Scraping ──────────────────────────────────────────────────────────────────

def fetch_theme_list(session: requests.Session) -> list[dict]:
    print("Fetching theme list from rockbox.org …", flush=True)
    r = anubis_get(session, ALL_THEMES)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")

    themes: list[dict] = []
    seen: set[str]     = set()

    for name_row in soup.find_all("tr"):
        ths = name_row.find_all("th")
        if not ths:
            continue
        detail_row = name_row.find_next_sibling("tr")
        if not detail_row:
            continue
        tds = detail_row.find_all("td")

        for i, th in enumerate(ths):
            name_link = th.find("a", href=re.compile(r"themeid"))
            if not name_link:
                continue
            m = re.search(r"themeid=(\d+)", name_link["href"])
            if not m:
                continue
            tid = m.group(1)
            if tid in seen:
                continue

            td = tds[i] if i < len(tds) else None
            if td is None:
                continue
            text = td.get_text(" ", strip=True)
            if "320x240" not in text:
                continue

            seen.add(tid)
            dl_link = td.find("a", href=re.compile(r"download\.php"))
            if not dl_link:
                continue
            href = dl_link["href"]
            if not href.startswith("http"):
                href = f"{SITE}/{href.lstrip('/')}"

            m_sz  = re.search(r"Size:\s*([\d.]+)\s*KB", text, re.I)
            themes.append({
                "name":     name_link.get_text(strip=True),
                "theme_id": tid,
                "url":      href,
                "kb":       float(m_sz.group(1)) if m_sz else 0.0,
            })

    print(f"  Found {len(themes)} themes at 320×240.", flush=True)
    return themes


# ── Download ──────────────────────────────────────────────────────────────────

def download_zip(
    session: requests.Session,
    theme: dict,
    dest_dir: Path,
) -> Path | None:
    fname = f"theme_{theme['theme_id']}.zip"
    dest  = dest_dir / fname
    if dest.exists() and dest.stat().st_size > 100:
        return dest
    try:
        r   = anubis_get(session, theme["url"])
        raw = r.content
        if raw[:2] != b"PK":
            print(f"  [NOT ZIP] {theme['name']} ({len(raw)}B)", flush=True)
            return None
        dest.write_bytes(raw)
        return dest
    except Exception as e:
        print(f"  [DL FAIL] {theme['name']}: {e}", flush=True)
        return None


# ── Convert + Validate ────────────────────────────────────────────────────────

def convert_theme(theme: dict, zip_path: Path, out_dir: Path) -> dict:
    log: list[str] = []
    t0 = time.monotonic()
    try:
        for _ in process_zip(
            zip_path, out_dir, SRC_WH, DST_WH,
            has_touchscreen=False,
            output_suffix="_y1",
            log=log.append,
        ):
            pass

        # Find output zip (process_zip names it after the inner theme folder)
        stem      = zip_path.stem
        out_zips  = sorted(out_dir.glob(f"{stem}_y1.zip"))
        if not out_zips:
            out_zips = sorted(out_dir.glob("*_y1.zip"), key=lambda p: p.stat().st_mtime)
        out_zip = out_zips[-1] if out_zips else None

        elapsed = time.monotonic() - t0

        val_issues: list[dict] = []
        if out_zip:
            tmp = Path(tempfile.mkdtemp(prefix="rb_val_"))
            try:
                with zipfile.ZipFile(out_zip) as z:
                    z.extractall(tmp)
                val_issues = validate_theme_dir(tmp, DST_WH, has_touchscreen=False)
            finally:
                shutil.rmtree(tmp, ignore_errors=True)

        errors   = [i for i in val_issues if i["level"] == "error"]
        warnings = [i for i in val_issues if i["level"] == "warning"]
        infos    = [i for i in val_issues if i["level"] == "info"]

        return {
            "status":          "ok" if out_zip else "no_output",
            "elapsed_s":       round(elapsed, 2),
            "output_zip":      str(out_zip) if out_zip else None,
            "val_errors":      errors,
            "val_warnings":    warnings,
            "val_infos":       infos,
            "val_error_count": len(errors),
            "val_warn_count":  len(warnings),
            "log":             log,
        }
    except Exception:
        return {
            "status":          "error",
            "elapsed_s":       round(time.monotonic() - t0, 2),
            "output_zip":      None,
            "val_errors":      [], "val_warnings":  [], "val_infos": [],
            "val_error_count": 0,  "val_warn_count": 0,
            "log":             log,
            "exception":       traceback.format_exc(),
        }


# ── HTML report ───────────────────────────────────────────────────────────────

def build_html_report(results: list[dict], out_path: Path) -> None:
    ok       = [r for r in results if r["status"] == "ok"]
    failed   = [r for r in results if r["status"] not in ("ok", "skipped")]
    skipped  = [r for r in results if r["status"] == "skipped"]
    clean    = [r for r in ok if r["val_error_count"] == 0 and r["val_warn_count"] == 0]
    has_warn = [r for r in ok if r["val_error_count"] == 0 and r["val_warn_count"] > 0]
    has_err  = [r for r in ok if r["val_error_count"] > 0]

    def badge(r):
        if r["status"] != "ok":
            return f'<span class="badge fail">{r["status"]}</span>'
        ve, vw = r["val_error_count"], r["val_warn_count"]
        if ve:   return f'<span class="badge err">{ve} err</span>'
        if vw:   return f'<span class="badge warn">{vw} warn</span>'
        return '<span class="badge clean">✓ clean</span>'

    def detail(r):
        parts = []
        exc = r.get("exception", "")
        if exc:
            parts.append(f'<pre class="exc">{exc[:500]}</pre>')
        for i in r.get("val_errors", []) + r.get("val_warnings", []):
            parts.append(
                f'<div class="issue {i["level"]}">'
                f'<code>{i["code"]}</code> '
                f'<span class="msg">{i["message"]}</span>'
                f'{"<span class=fix>→ " + i["fix"] + "</span>" if i.get("fix") else ""}'
                f'</div>'
            )
        return "".join(parts)

    rows = []
    for r in results:
        rows.append(
            f'<tr data-status="{r["status"]}" data-ve="{r["val_error_count"]}" '
            f'data-vw="{r["val_warn_count"]}">'
            f'<td><a href="{SITE}/index.php?themeid={r["theme_id"]}" target="_blank">'
            f'{r["name"]}</a></td>'
            f'<td class="center">{badge(r)}</td>'
            f'<td class="num">{r["elapsed_s"]}s</td>'
            f'<td class="num">{r["kb"]} KB</td>'
            f'<td class="det">{detail(r)}</td>'
            f'</tr>'
        )

    ts   = datetime.now().strftime("%Y-%m-%d %H:%M")
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Y1 Theme Conversion Report</title>
<style>
:root {{
  --bg:#0D0F10; --panel:#161A1D; --border:#252A2E;
  --red:#E12D47; --grn:#4EC94E; --yel:#E8A030;
  --fg:#E8E6E1;  --muted:#5A6370; --blue:#4C9FE0;
  --log:#0A0C0D;
}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:var(--bg);color:var(--fg);font:14px/1.5 'Segoe UI',Ubuntu,sans-serif;padding:24px}}
h1{{color:var(--red);font-size:1.6em;margin-bottom:4px}}
.sub{{color:var(--muted);font-size:.85em;margin-bottom:20px}}
.stats{{display:flex;gap:16px;flex-wrap:wrap;margin-bottom:20px}}
.stat{{background:var(--panel);border:1px solid var(--border);border-radius:8px;
       padding:12px 20px;min-width:110px}}
.stat .n{{font-size:2em;font-weight:700;color:var(--grn)}}
.stat .n.r{{color:var(--red)}} .stat .n.y{{color:var(--yel)}}
.stat .l{{color:var(--muted);font-size:.75em;margin-top:4px}}
.controls{{display:flex;gap:10px;align-items:center;margin-bottom:12px;flex-wrap:wrap}}
input[type=search]{{background:var(--panel);color:var(--fg);border:1px solid var(--border);
  border-radius:4px;padding:6px 12px;font-size:.9em;width:260px}}
select{{background:var(--panel);color:var(--fg);border:1px solid var(--border);
  border-radius:4px;padding:6px 10px;font-size:.9em}}
table{{width:100%;border-collapse:collapse;font-size:.83em}}
th{{background:var(--panel);color:var(--muted);text-align:left;padding:8px 10px;
    border-bottom:2px solid var(--border);white-space:nowrap}}
td{{padding:5px 10px;border-bottom:1px solid #1A1E22;vertical-align:top}}
tr:hover td{{background:var(--panel)}}
.center{{text-align:center}} .num{{text-align:right;color:var(--muted)}}
a{{color:var(--blue);text-decoration:none}} a:hover{{text-decoration:underline}}
.badge{{display:inline-block;padding:2px 8px;border-radius:4px;font-size:.78em;font-weight:700}}
.badge.clean{{background:#1A3A1A;color:var(--grn)}}
.badge.warn {{background:#3A2A10;color:var(--yel)}}
.badge.err  {{background:#3A1010;color:var(--red)}}
.badge.fail {{background:#3A1010;color:var(--red)}}
.issue{{margin:2px 0;font-size:.8em}}
.issue.error{{color:var(--red)}} .issue.warning{{color:var(--yel)}}
.issue .msg{{color:var(--muted)}}
.issue .fix{{color:var(--grn);font-style:italic;margin-left:4px}}
pre.exc{{background:var(--log);color:var(--red);padding:8px;border-radius:4px;
         overflow-x:auto;font-size:.75em;max-height:120px;overflow-y:auto}}
code{{font-size:.85em;color:#A8C0FF}}
</style>
</head>
<body>
<h1>Y1 Theme Conversion Report</h1>
<p class="sub">320×240 → 480×360 &nbsp;·&nbsp; {ts} &nbsp;·&nbsp;
  <a href="{ALL_THEMES}" target="_blank">themes.rockbox.org</a></p>

<div class="stats">
  <div class="stat"><div class="n">{len(results)}</div><div class="l">Total</div></div>
  <div class="stat"><div class="n">{len(ok)}</div><div class="l">Converted</div></div>
  <div class="stat"><div class="n">{len(clean)}</div><div class="l">✓ Clean</div></div>
  <div class="stat"><div class="n y">{len(has_warn)}</div><div class="l">Warnings</div></div>
  <div class="stat"><div class="n r">{len(has_err)}</div><div class="l">Val errors</div></div>
  <div class="stat"><div class="n r">{len(failed)}</div><div class="l">Failed</div></div>
  <div class="stat"><div class="n y">{len(skipped)}</div><div class="l">Skipped</div></div>
</div>

<div class="controls">
  <input type="search" id="q" placeholder="Filter by name…" oninput="filter()">
  <select id="sf" onchange="filter()">
    <option value="">All statuses</option>
    <option value="ok-clean">✓ Clean</option>
    <option value="ok-warn">Warnings only</option>
    <option value="ok-err">Validation errors</option>
    <option value="fail">Conversion failed</option>
  </select>
  <span id="count" style="color:var(--muted);font-size:.85em"></span>
</div>

<table id="tbl">
<thead>
<tr><th>Theme</th><th>Result</th><th>Time</th><th>Size</th><th>Details</th></tr>
</thead>
<tbody>
{"".join(rows)}
</tbody>
</table>

<script>
const tbody = document.querySelector('#tbl tbody');
const rows  = [...tbody.querySelectorAll('tr')];
const count = document.getElementById('count');
function filter() {{
  const q  = document.getElementById('q').value.toLowerCase();
  const sf = document.getElementById('sf').value;
  let vis  = 0;
  rows.forEach(tr => {{
    const txt = tr.textContent.toLowerCase();
    const st  = tr.dataset.status;
    const ve  = +tr.dataset.ve, vw = +tr.dataset.vw;
    let show  = (!q || txt.includes(q));
    if (show && sf) {{
      if (sf === 'ok-clean') show = st === 'ok' && ve === 0 && vw === 0;
      else if (sf === 'ok-warn')  show = st === 'ok' && ve === 0 && vw > 0;
      else if (sf === 'ok-err')   show = st === 'ok' && ve > 0;
      else if (sf === 'fail')     show = st !== 'ok' && st !== 'skipped';
    }}
    tr.style.display = show ? '' : 'none';
    if (show) vis++;
  }});
  count.textContent = vis + ' of ' + rows.length + ' shown';
}}
filter();
</script>
</body>
</html>"""
    out_path.write_text(html, encoding="utf-8")


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    ap = argparse.ArgumentParser(description="Scrape + convert Rockbox themes for Y1")
    ap.add_argument("--limit",         type=int, default=0,  help="Max themes (0=all)")
    ap.add_argument("--workers",       type=int, default=6,  help="Download threads")
    ap.add_argument("--out",           default="y1_themes",  help="Output directory")
    ap.add_argument("--skip-existing", action="store_true",  help="Skip already-converted ZIPs")
    args = ap.parse_args()

    out_dir  = Path(args.out)
    zip_dir  = out_dir / "zips"
    conv_dir = out_dir / "converted"
    zip_dir.mkdir(parents=True, exist_ok=True)
    conv_dir.mkdir(parents=True, exist_ok=True)

    session = requests.Session()
    session.headers["User-Agent"] = UA
    session.headers["Accept"]     = "text/html,application/xhtml+xml,*/*"
    session.headers["Referer"]    = SITE + "/"

    # 1. Scrape
    themes = fetch_theme_list(session)
    if args.limit:
        themes = themes[: args.limit]
    total  = len(themes)
    print(f"Processing {total} themes → {out_dir}/\n")

    # 2. Download (parallel)
    print(f"Downloading ZIPs ({args.workers} threads) …", flush=True)
    downloaded: list[tuple[dict, Path | None]] = [None] * total  # type: ignore

    def _dl(item):
        idx, theme = item
        path = download_zip(session, theme, zip_dir)
        kb   = f"{path.stat().st_size // 1024}KB" if path else "FAIL"
        print(f"  [{idx+1:4d}/{total}] {theme['name'][:40]:40s} {kb}", flush=True)
        return idx, theme, path

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = [ex.submit(_dl, (i, t)) for i, t in enumerate(themes)]
        for fut in concurrent.futures.as_completed(futs):
            idx, theme, path = fut.result()
            downloaded[idx] = (theme, path)

    # 3. Convert (serial — PIL not thread-safe for writes)
    print(f"\nConverting …", flush=True)
    results: list[dict] = []
    ok_count = fail_count = skip_count = 0

    for i, (theme, zip_path) in enumerate(downloaded, 1):
        if zip_path is None:
            results.append({**theme, "status": "skipped", "elapsed_s": 0,
                            "output_zip": None, "val_errors": [], "val_warnings": [],
                            "val_infos": [], "val_error_count": 0, "val_warn_count": 0,
                            "log": ["download failed"]})
            skip_count += 1
            continue

        out_stem = f"theme_{theme['theme_id']}_y1.zip"
        if args.skip_existing and (conv_dir / out_stem).exists():
            results.append({**theme, "status": "ok", "elapsed_s": 0,
                            "output_zip": str(conv_dir / out_stem),
                            "val_errors": [], "val_warnings": [], "val_infos": [],
                            "val_error_count": 0, "val_warn_count": 0,
                            "log": ["(cached)"]})
            skip_count += 1
            continue

        res = convert_theme(theme, zip_path, conv_dir)
        results.append({**theme, **res})

        ve, vw = res["val_error_count"], res["val_warn_count"]
        if res["status"] == "ok":
            tag  = "✅" if not ve else ("⚠ " if not vw else "⚠ ")
            info = f"  {ve}err" if ve else (f"  {vw}warn" if vw else "")
            print(f"  [{i:4d}/{total}] {tag} {theme['name'][:46]:46s} {res['elapsed_s']}s{info}",
                  flush=True)
            ok_count += 1
        else:
            print(f"  [{i:4d}/{total}] ❌ {theme['name'][:46]:46s} {res['status']}",
                  flush=True)
            fail_count += 1

        # Save checkpoint every 50 themes
        if i % 50 == 0:
            _write_report(results, out_dir)
            print(f"  [checkpoint saved]", flush=True)

    _write_report(results, out_dir)
    report_html = out_dir / "report.html"
    report_json = out_dir / "report.json"

    print(f"""
╔══════════════════════════════════════════════╗
║  Done!  {ok_count:4d} ok  |  {fail_count:4d} failed  |  {skip_count:4d} skipped  ║
╚══════════════════════════════════════════════╝
  HTML report : {report_html}
  JSON report : {report_json}
  Converted   : {conv_dir}
""")


def _write_report(results, out_dir):
    json_path = out_dir / "report.json"
    html_path = out_dir / "report.html"
    json_path.write_text(json.dumps(results, indent=2, default=str), encoding="utf-8")
    build_html_report(results, html_path)


if __name__ == "__main__":
    main()
