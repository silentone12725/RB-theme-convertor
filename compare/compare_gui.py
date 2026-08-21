#!/usr/bin/env python3
"""
WPS Comparison Tool
Left: sorted list of themes with similarity score
Right: sim screenshot vs reference screenshot side-by-side
Keys: ↑↓ navigate  |  F  flag/unflag similarity  |  U  flag/unflag UI issue  |  /  filter
"""

import json, threading
from pathlib import Path
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import numpy as np

BASE       = Path(__file__).parent
WPS_DIR    = BASE / "wps_screenshots"
REF_DIR    = BASE / "ref_screenshots"
FLAGS_F    = BASE / "theme_flags.json"
UI_FLAGS_F = BASE / "theme_ui_flags.json"

# ── similarity ────────────────────────────────────────────────────────────────

def _similarity(p1, p2):
    """
    Normalised-cross-correlation of grayscale edge maps.
    Returns 0.0–1.0.  -1 if either image can't be loaded.
    """
    SIZE = (160, 120)
    try:
        def edges(path):
            img = Image.open(path).resize(SIZE, Image.LANCZOS).convert("L")
            a = np.array(img, dtype=float)
            gx = np.diff(a, axis=1, prepend=a[:, :1])
            gy = np.diff(a, axis=0, prepend=a[:1, :])
            return np.sqrt(gx**2 + gy**2)

        e1, e2 = edges(p1), edges(p2)
        e1 -= e1.mean(); e2 -= e2.mean()
        denom = (np.std(e1) * np.std(e2)) or 1e-9
        ncc = float(np.mean(e1 * e2) / denom)
        return round(max(0.0, min(1.0, (ncc + 1) / 2)), 3)
    except Exception:
        return -1.0


# ── colours ───────────────────────────────────────────────────────────────────

def score_color(score):
    if score < 0:
        return "#888888"
    if score < 0.40:
        return "#e05050"
    if score < 0.60:
        return "#e0a030"
    return "#50b050"


# ── main app ──────────────────────────────────────────────────────────────────

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("WPS Comparison Tool")
        self.geometry("1440x900")
        self.configure(bg="#1e1e2e")

        # State
        self.flags    = {}   # stem → True  (similarity / layout mismatch)
        self.ui_flags = {}   # stem → True  (UI / rendering issue)
        self.scores   = {}   # stem → score
        self.themes   = []   # list of stems (sorted)
        self.filtered = []
        self._filter  = ""
        self._sort_by = tk.StringVar(value="score")
        self._ph_sim  = None
        self._ph_ref  = None
        self._computing = False

        if FLAGS_F.exists():
            self.flags = json.loads(FLAGS_F.read_text())
        if UI_FLAGS_F.exists():
            self.ui_flags = json.loads(UI_FLAGS_F.read_text())

        self._build_ui()
        self._load_themes()

    # ── UI construction ───────────────────────────────────────────────────────

    def _build_ui(self):
        self.columnconfigure(0, weight=0)
        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)

        # ── left panel ──
        left = tk.Frame(self, bg="#1e1e2e", width=340)
        left.grid(row=0, column=0, sticky="nsew", padx=(8,0), pady=8)
        left.grid_propagate(False)
        left.columnconfigure(0, weight=1)
        left.rowconfigure(2, weight=1)

        # Title + stats
        tk.Label(left, text="WPS Themes", bg="#1e1e2e", fg="#cdd6f4",
                 font=("sans-serif", 13, "bold")).grid(row=0, column=0, sticky="w", pady=(0,4))

        self._stat_lbl = tk.Label(left, text="", bg="#1e1e2e", fg="#6c7086",
                                  font=("sans-serif", 9))
        self._stat_lbl.grid(row=0, column=0, sticky="e")

        # Search + sort bar
        bar = tk.Frame(left, bg="#1e1e2e")
        bar.grid(row=1, column=0, sticky="ew", pady=(0,4))
        bar.columnconfigure(0, weight=1)

        self._search_var = tk.StringVar()
        self._search_var.trace_add("write", lambda *_: self._apply_filter())
        search = tk.Entry(bar, textvariable=self._search_var,
                          bg="#313244", fg="#cdd6f4", insertbackground="#cdd6f4",
                          relief="flat", font=("monospace", 10))
        search.grid(row=0, column=0, sticky="ew", ipady=4)
        tk.Label(bar, text="⌕", bg="#1e1e2e", fg="#6c7086",
                 font=("sans-serif", 12)).grid(row=0, column=1, padx=(4,0))

        sort_frame = tk.Frame(left, bg="#1e1e2e")
        sort_frame.grid(row=2, column=0, sticky="ew", pady=(0,2))
        tk.Label(sort_frame, text="Sort:", bg="#1e1e2e", fg="#6c7086",
                 font=("sans-serif", 9)).pack(side="left")
        for val, txt in [("score","score↑"), ("name","name"), ("flagged","flagged")]:
            tk.Radiobutton(sort_frame, text=txt, variable=self._sort_by, value=val,
                           bg="#1e1e2e", fg="#89b4fa", selectcolor="#1e1e2e",
                           activebackground="#1e1e2e", font=("sans-serif", 9),
                           command=self._apply_filter).pack(side="left", padx=4)

        # Listbox
        lb_frame = tk.Frame(left, bg="#313244")
        lb_frame.grid(row=3, column=0, sticky="nsew")
        left.rowconfigure(3, weight=1)

        self.listbox = tk.Listbox(
            lb_frame, bg="#313244", fg="#cdd6f4",
            selectbackground="#45475a", selectforeground="#cdd6f4",
            font=("monospace", 10), relief="flat", borderwidth=0,
            activestyle="none", highlightthickness=0,
        )
        sb = ttk.Scrollbar(lb_frame, orient="vertical", command=self.listbox.yview)
        self.listbox.configure(yscrollcommand=sb.set)
        self.listbox.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")
        self.listbox.bind("<<ListboxSelect>>", self._on_select)
        self.listbox.bind("<KeyPress-f>", self._toggle_flag)
        self.listbox.bind("<KeyPress-F>", self._toggle_flag)
        self.listbox.bind("<KeyPress-u>", self._toggle_ui_flag)
        self.listbox.bind("<KeyPress-U>", self._toggle_ui_flag)

        # Bottom buttons
        btn_frame = tk.Frame(left, bg="#1e1e2e")
        btn_frame.grid(row=4, column=0, sticky="ew", pady=(6,0))

        tk.Button(btn_frame, text="F  Flag", command=self._toggle_flag,
                  bg="#f38ba8", fg="#1e1e2e", relief="flat", font=("sans-serif",10,"bold"),
                  padx=8, pady=4).pack(side="left", padx=(0,4))
        tk.Button(btn_frame, text="U  UI Issue", command=self._toggle_ui_flag,
                  bg="#cba6f7", fg="#1e1e2e", relief="flat", font=("sans-serif",10,"bold"),
                  padx=8, pady=4).pack(side="left", padx=(0,4))
        tk.Button(btn_frame, text="Auto-flag <0.40", command=self._auto_flag,
                  bg="#fab387", fg="#1e1e2e", relief="flat", font=("sans-serif",10),
                  padx=8, pady=4).pack(side="left", padx=(0,4))
        tk.Button(btn_frame, text="Export", command=self._export,
                  bg="#89b4fa", fg="#1e1e2e", relief="flat", font=("sans-serif",10),
                  padx=8, pady=4).pack(side="right")

        # Progress bar (for similarity computation)
        self.progress = ttk.Progressbar(left, mode="determinate")
        self.progress.grid(row=5, column=0, sticky="ew", pady=(4,0))

        # ── right panel ──
        right = tk.Frame(self, bg="#181825")
        right.grid(row=0, column=1, sticky="nsew", padx=8, pady=8)
        right.columnconfigure(0, weight=1)
        right.columnconfigure(1, weight=1)
        right.rowconfigure(1, weight=1)

        # Header labels
        sim_hdr = tk.Frame(right, bg="#181825")
        sim_hdr.grid(row=0, column=0, sticky="ew", pady=(0,4))
        self._sim_lbl = tk.Label(sim_hdr, text="Simulator (480×360)",
                                  bg="#181825", fg="#89b4fa",
                                  font=("sans-serif", 11, "bold"))
        self._sim_lbl.pack(side="left")

        ref_hdr = tk.Frame(right, bg="#181825")
        ref_hdr.grid(row=0, column=1, sticky="ew", pady=(0,4))
        self._ref_lbl = tk.Label(ref_hdr, text="Reference (320×240)",
                                  bg="#181825", fg="#a6e3a1",
                                  font=("sans-serif", 11, "bold"))
        self._ref_lbl.pack(side="left")
        self._score_lbl = tk.Label(ref_hdr, text="", bg="#181825",
                                    font=("sans-serif", 11, "bold"))
        self._score_lbl.pack(side="right", padx=8)

        # Image canvases
        self._sim_canvas = tk.Label(right, bg="#11111b", relief="flat",
                                     anchor="center", cursor="arrow")
        self._sim_canvas.grid(row=1, column=0, sticky="nsew", padx=(0,4))

        self._ref_canvas = tk.Label(right, bg="#11111b", relief="flat",
                                     anchor="center")
        self._ref_canvas.grid(row=1, column=1, sticky="nsew", padx=(4,0))

        # Status bar
        self._status = tk.Label(self, text="Loading…", bg="#1e1e2e", fg="#6c7086",
                                 font=("sans-serif", 9), anchor="w")
        self._status.grid(row=1, column=0, columnspan=2, sticky="ew", padx=8)

        # Bind resize
        self.bind("<Configure>", self._on_resize)

    # ── data loading ──────────────────────────────────────────────────────────

    def _load_themes(self):
        sims = {p.stem: p for p in WPS_DIR.glob("*.png")}
        refs = {p.stem: p for p in REF_DIR.glob("*.png")}
        all_stems = sorted(sims.keys())
        self.themes = all_stems
        self._sims = sims
        self._refs = refs
        self._compute_scores()

    def _compute_scores(self):
        self._computing = True
        total = len(self.themes)
        self.progress["maximum"] = total

        def worker():
            for i, stem in enumerate(self.themes):
                if stem not in self.scores:
                    sp = self._sims.get(stem)
                    rp = self._refs.get(stem)
                    if sp and rp:
                        self.scores[stem] = _similarity(sp, rp)
                    else:
                        self.scores[stem] = -1.0   # no reference
                self.after(0, lambda i=i: self._progress_update(i+1, total))
            self.after(0, self._done_computing)

        threading.Thread(target=worker, daemon=True).start()

    def _progress_update(self, done, total):
        self.progress["value"] = done
        pct = done * 100 // total
        self._status.config(text=f"Computing similarity… {done}/{total} ({pct}%)")
        if done % 30 == 0 or done == total:
            self._apply_filter()

    def _done_computing(self):
        self._computing = False
        self._apply_filter()
        self._status.config(text=f"Ready — {len(self.themes)} themes loaded")
        self.progress["value"] = 0

    # ── filtering / sorting ───────────────────────────────────────────────────

    def _apply_filter(self, *_):
        q = self._search_var.get().lower()
        sort = self._sort_by.get()

        filtered = [s for s in self.themes if q in s.lower()]
        if sort == "flagged":
            # flagged (either kind) first, then by score
            filtered = sorted(filtered, key=lambda s: (
                s not in self.flags and s not in self.ui_flags,
                self.scores.get(s, 2)
            ))
        elif sort == "score":
            # no-ref themes go to the bottom; uncomputed use 2.0
            filtered = sorted(filtered, key=lambda s: (s not in self._refs, self.scores.get(s, 2.0)))
        else:
            filtered = sorted(filtered, key=str.lower)

        sel_stem = self._current_stem()

        self.filtered = filtered
        self.listbox.delete(0, tk.END)
        sel_idx = 0
        for i, stem in enumerate(filtered):
            score   = self.scores.get(stem, -1.0)
            has_ref = stem in self._refs
            sim_f   = stem in self.flags
            ui_f    = stem in self.ui_flags

            # Two flag columns: ⚑ (similarity) and ⚠ (UI)
            f1 = "⚑" if sim_f else " "
            f2 = "⚠" if ui_f  else " "

            if not has_ref:
                score_str = " no ref"
            elif score < 0:
                score_str = " ?.???"
            else:
                score_str = f" {score:5.3f}"

            ref_mark = " " if has_ref else "∅"
            self.listbox.insert(tk.END, f"{f1}{f2}{score_str}{ref_mark} {stem}")

            if sim_f and ui_f:
                color = "#f38ba8"          # both → pink (sim flag dominates)
            elif sim_f:
                color = "#f38ba8"          # pink
            elif ui_f:
                color = "#cba6f7"          # purple
            elif has_ref:
                color = score_color(score)
            else:
                color = "#888888"
            self.listbox.itemconfig(i, fg=color)

            if stem == sel_stem:
                sel_idx = i

        flagged_sim = sum(1 for s in self.flags    if s in self.themes)
        flagged_ui  = sum(1 for s in self.ui_flags if s in self.themes)
        no_ref      = sum(1 for s in self.themes   if s not in self._refs)
        self._stat_lbl.config(
            text=f"{flagged_sim}⚑  {flagged_ui}⚠  {no_ref}∅  {len(filtered)}/{len(self.themes)}"
        )

        if self.filtered:
            self.listbox.selection_clear(0, tk.END)
            self.listbox.selection_set(sel_idx)
            self.listbox.see(sel_idx)
            if not sel_stem or sel_stem not in filtered:
                self._show(self.filtered[sel_idx])

    def _current_stem(self):
        sel = self.listbox.curselection()
        if sel and self.filtered:
            idx = sel[0]
            if idx < len(self.filtered):
                return self.filtered[idx]
        return None

    # ── selection handler ─────────────────────────────────────────────────────

    def _on_select(self, _event=None):
        stem = self._current_stem()
        if stem:
            self._show(stem)

    def _show(self, stem):
        self._current_theme = stem
        sim_path = self._sims.get(stem)
        ref_path = self._refs.get(stem)
        score    = self.scores.get(stem, -1.0)

        # Build flag badge for the header
        badges = []
        if stem in self.flags:
            badges.append("⚑ FLAGGED")
        if stem in self.ui_flags:
            badges.append("⚠ UI ISSUE")
        badge_txt = "  " + "  ".join(badges) if badges else ""
        self._sim_lbl.config(text=f"Simulator — {stem}{badge_txt}")

        if score >= 0:
            color = score_color(score)
            self._score_lbl.config(text=f"sim={score:.3f}", fg=color)
        else:
            self._score_lbl.config(text="no ref", fg="#888888")

        self.update_idletasks()
        cw = max(self._sim_canvas.winfo_width(), 400)
        ch = max(self._sim_canvas.winfo_height(), 300)

        def load(path, bg="#11111b"):
            if not path or not path.exists():
                img = Image.new("RGB", (cw, ch), bg)
                return img
            img = Image.open(path).convert("RGB")
            img.thumbnail((cw, ch), Image.LANCZOS)
            return img

        self._ph_sim = ImageTk.PhotoImage(load(sim_path))
        self._ph_ref = ImageTk.PhotoImage(load(ref_path, "#11111b"))
        self._sim_canvas.config(image=self._ph_sim)
        self._ref_canvas.config(image=self._ph_ref)

        ref_txt = f"Reference — {stem}" if ref_path else "Reference — ∅ no match"
        self._ref_lbl.config(text=ref_txt,
                              fg="#a6e3a1" if ref_path else "#888888")

        self._status.config(
            text=f"{stem}  |  sim={sim_path}  |  ref={ref_path or 'N/A'}"
        )

    def _on_resize(self, _event=None):
        stem = getattr(self, "_current_theme", None)
        if stem:
            self.after(50, lambda: self._show(stem))

    # ── actions ───────────────────────────────────────────────────────────────

    def _toggle_flag(self, _event=None):
        stem = self._current_stem()
        if not stem:
            return
        if stem in self.flags:
            del self.flags[stem]
        else:
            self.flags[stem] = True
        self._save_flags()
        self._apply_filter()

    def _toggle_ui_flag(self, _event=None):
        stem = self._current_stem()
        if not stem:
            return
        if stem in self.ui_flags:
            del self.ui_flags[stem]
        else:
            self.ui_flags[stem] = True
        self._save_ui_flags()
        self._apply_filter()

    def _auto_flag(self):
        count = 0
        for stem, score in self.scores.items():
            if 0.0 <= score < 0.40 and stem not in self.flags:
                self.flags[stem] = True
                count += 1
        self._save_flags()
        self._apply_filter()
        self._status.config(text=f"Auto-flagged {count} themes with score < 0.40")

    def _export(self):
        lines = []
        sim_flagged = sorted(self.flags.keys())
        ui_flagged  = sorted(self.ui_flags.keys())
        if sim_flagged:
            lines.append("# Similarity / layout mismatch")
            lines.extend(sim_flagged)
        if ui_flagged:
            if lines:
                lines.append("")
            lines.append("# UI / rendering issues")
            lines.extend(ui_flagged)
        out = BASE / "flagged_themes.txt"
        out.write_text("\n".join(lines) + "\n")
        self._status.config(
            text=f"Exported {len(sim_flagged)} flagged + {len(ui_flagged)} UI-flagged → {out}"
        )

    def _save_flags(self):
        FLAGS_F.write_text(json.dumps(self.flags, indent=2))

    def _save_ui_flags(self):
        UI_FLAGS_F.write_text(json.dumps(self.ui_flags, indent=2))


# ── entry point ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    app = App()
    app.mainloop()
