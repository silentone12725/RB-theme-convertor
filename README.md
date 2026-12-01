# Rockbox Y1 Themes

**729 Rockbox WPS themes** converted from 320×240 (iPod 6G) to **480×360** for the Shanling Y1.
Themes were automatically rescaled using the bundled [Theme Rescaler](rb_theme_converter_api.py).

| | |
|---|---|
| Converted successfully | 743 |
| Catalogued below (families + standalone) | 729 (423 in 82 families, 306 standalone) |
| Flagged for layout or rendering glitches | 236 (in `compare/flagged_themes.txt`) |
| ✅ Glitch-free set (theme configs in the release) | 472 |

> **Verification limit:** the converted themes were checked only through screenshots of the **now-playing music screen** (the while-playing screen). The rest of the interface (menus, file browser, settings and so on) was not checked and may look different or glitchy.

---

## Using the themes

1. Pick a theme from the catalogue below and download the archives from the [latest release](../../releases/latest): `safe_themes.tar` (743 theme zips plus 472 configs for the glitch-free set) and `y1_themes_converted.tar` (every converted theme, named by Rockbox theme id).
2. Extract the theme zip at the root of the player's storage so its `.rockbox/` folders merge with the existing ones.
3. On the player, open **Settings -> Theme Settings -> Browse Themes** and select it.

## Converting a theme yourself

The converter rescales skin files (`.wps`, `.rwps`, `.sbs`, `.rsbs`, `.fms`, `.rfms`), their `.bmp` and `.png` images and the paths in the theme `.cfg`. Defaults are 320x240 in, 480x360 out; small icons use nearest-neighbour scaling so they stay sharp.

```bash
pip install -r requirements.txt
```

| Tool | How to run | What it does |
|---|---|---|
| API server | `uvicorn rb_theme_converter_api:app --port 8000` | Web UI at `/ui`; `POST /convert` (theme zip in, converted zip out), `POST /validate`, `GET /presets`, `GET /cfg-defaults`; Swagger docs at `/docs` |
| Desktop GUI | `python rb_theme_converter_gui.py` | Single-file tkinter app with the same engine |
| Batch scraper | `python scrape_and_convert.py --limit 20 --workers 2 --skip-existing` | Finds 320x240 themes on themes.rockbox.org, downloads and converts them, validates the output, writes `report.json` and `report.html`. Keep the worker count low and respect the site. |

The engine is copied into both the GUI and the API file, and `scrape_and_convert.py` loads it from the GUI file, so a fix in one must be mirrored in the others.

## Checking the results

- `simulator/sim_control.py` drives a Rockbox simulator build (set `ROCKBOX_SIM_BINARY` to the `rockboxui` path; it needs `ydotool` and X11/XWayland) and `simulator/run_batch.py` takes a while-playing-screen screenshot of every theme into `wps_screenshots/`.
- `compare/compare_gui.py` shows each simulator screenshot beside the original reference in `compare/ref_screenshots/`, with an edge-map similarity score. Press `F` to flag a layout mismatch, `U` to flag a UI issue.
- Only the now-playing screen is compared. Menus, the file browser and other screens were not checked, so they may differ.
- The flagged themes are listed in `compare/flagged_themes.txt`. The "safe" themes are the ones that came through this comparison without being flagged.

## Repository layout

```
rb_theme_converter_api.py   FastAPI server and web UI
rb_theme_converter_gui.py   tkinter GUI (engine lives here)
scrape_and_convert.py       scrape + batch convert
simulator/                  Rockbox simulator control and screenshot batch
compare/                    comparison tool, reference screenshots, flags
report: y1_themes/report.json lists all 743 conversions; the zips are release downloads, not in git
sources/                    local source downloads (git-ignored)
```

## Credits and licensing

Every theme is the work of its original author (credited per family below) and was rescaled here for the Shanling Y1. The Rockbox theme guidelines require that themes on themes.rockbox.org carry a clear licence that lets Rockbox redistribute them, ideally CC BY-SA.

Of the 472 glitch-free theme configs, 339 state a licence in the header (249 CC BY-SA, 14 CC BY-NC, 11 CC BY, 4 GPL, 61 worded unclearly) and 133 state none in the file, so check those on the theme's page on themes.rockbox.org. The per-theme result is in [`THEME_LICENSES.csv`](THEME_LICENSES.csv).

Rescaled themes are adaptations. Keep the author credit, say that they were resized to 480x360, and share them under the same licence; do not use the CC BY-NC ones commercially. The converter code (the Python scripts, API and GUI) is released under the [MIT licence](LICENSE). That licence does not cover the themes, which stay under their authors' licences. The idea of scaling icons of 32 px or less with nearest-neighbour resampling also appears in thinkVHS's separate "Rockbox Theme Rescaler" script.

---

## Contents

- [Using the themes](#using-the-themes)
- [Converting a theme yourself](#converting-a-theme-yourself)
- [Checking the results](#checking-the-results)
- [Credits and licensing](#credits-and-licensing)
- [Theme Families](#theme-families)
- [Standalone Themes](#standalone-themes)
- [✅ Safe Themes](#-safe-themes)

---

## Theme Families

<table><tr>
<td><a href="#cabbie">Cabbie</a> <sup>20</sup></td>
<td><a href="#dgt">DGT</a> <sup>19</sup></td>
<td><a href="#googley-classic">Googley Classic</a> <sup>7</sup></td>
<td><a href="#newcatcher">NewCatcher</a> <sup>10</sup></td>
<td><a href="#newclix">newClix</a> <sup>8</sup></td>
</tr><tr>
<td><a href="#onebit--onebit">OneBit / ONE_BIT</a> <sup>21</sup></td>
<td><a href="#photoskins">photoSkins</a> <sup>14</sup></td>
<td><a href="#snarty--snazz">SNARTY / SNAZZ</a> <sup>16</sup></td>
<td><a href="#slatey--slateypod">Slatey / SlateyPod</a> <sup>10</sup></td>
<td><a href="#snowoasis--carlos-pixel">Snowoasis / Carlos Pixel</a> <sup>5</sup></td>
</tr><tr>
<td><a href="#fp-travel">FP Travel</a> <sup>8</sup></td>
<td><a href="#af">AF</a> <sup>9</sup></td>
<td><a href="#artin">ARTin</a> <sup>4</sup></td>
<td><a href="#ash">Ash</a> <sup>5</sup></td>
<td><a href="#eight">Eight</a> <sup>7</sup></td>
</tr><tr>
<td><a href="#glow">Glow</a> <sup>6</sup></td>
<td><a href="#greyt">GreyT</a> <sup>5</sup></td>
<td><a href="#hipod">HiPod</a> <sup>3</sup></td>
<td><a href="#iclassic">iClassic</a> <sup>9</sup></td>
<td><a href="#ipodmod">ipodmod</a> <sup>5</sup></td>
</tr><tr>
<td><a href="#iris">iris</a> <sup>4</sup></td>
<td><a href="#ipod-refresh">iPod-reFresh</a> <sup>4</sup></td>
<td><a href="#irb--ivideo">iRB / iVideo</a> <sup>5</sup></td>
<td><a href="#kyo-rocked">kyo-rocked</a> <sup>4</sup></td>
<td><a href="#lcars">LCARS</a> <sup>2</sup></td>
</tr><tr>
<td><a href="#macclassic">MacClassic</a> <sup>3</sup></td>
<td><a href="#minecraft">minecraft</a> <sup>4</sup></td>
<td><a href="#mipod">MiPod</a> <sup>2</sup></td>
<td><a href="#monica-g">Monica G.</a> <sup>11</sup></td>
<td><a href="#moribund">moribund</a> <sup>2</sup></td>
</tr><tr>
<td><a href="#mountain">Mountain</a> <sup>2</sup></td>
<td><a href="#neon--neongrey">Neon / NeonGrey</a> <sup>6</sup></td>
<td><a href="#obsede">Obsede'</a> <sup>3</sup></td>
<td><a href="#phil-dennison">Phil Dennison</a> <sup>6</sup></td>
<td><a href="#air">Air</a> <sup>10</sup></td>
</tr><tr>
<td><a href="#redux">Redux</a> <sup>10</sup></td>
<td><a href="#rhombic">Rhombic</a> <sup>3</sup></td>
<td><a href="#rockboxed--rbx">Rockboxed / RBx</a> <sup>7</sup></td>
<td><a href="#rockster">Rockster</a> <sup>5</sup></td>
<td><a href="#romanetto">Romanetto</a> <sup>3</sup></td>
</tr><tr>
<td><a href="#twoforty">TwoForty</a> <sup>5</sup></td>
<td><a href="#widepod--wide">Widepod / Wide</a> <sup>4</sup></td>
<td><a href="#win95">win95</a> <sup>2</sup></td>
<td><a href="#adwaitapod">adwaitapod</a> <sup>5</sup></td>
<td><a href="#alternative">alternative</a> <sup>4</sup></td>
</tr><tr>
<td><a href="#amarok">amarok</a> <sup>5</sup></td>
<td><a href="#aero">Aero</a> <sup>3</sup></td>
<td><a href="#breezepod">breezepod</a> <sup>2</sup></td>
<td><a href="#carbonplus">carbon_plus</a> <sup>4</sup></td>
<td><a href="#cni">cni</a> <sup>8</sup></td>
</tr><tr>
<td><a href="#dolcemente">dolcemente</a> <sup>2</sup></td>
<td><a href="#dst">dst</a> <sup>2</sup></td>
<td><a href="#epilogue">Epilogue</a> <sup>2</sup></td>
<td><a href="#exit">Exit</a> <sup>2</sup></td>
<td><a href="#freshos">FreshOS</a> <sup>2</sup></td>
</tr><tr>
<td><a href="#frostbox">FrostBox</a> <sup>4</sup></td>
<td><a href="#glassy--quilt">Glassy / Quilt</a> <sup>8</sup></td>
<td><a href="#glassnshadows">glassnshadows</a> <sup>4</sup></td>
<td><a href="#grunge">grunge</a> <sup>2</sup></td>
<td><a href="#hills">Hills</a> <sup>2</sup></td>
</tr><tr>
<td><a href="#iblike">IBLike</a> <sup>2</sup></td>
<td><a href="#il">IL</a> <sup>2</sup></td>
<td><a href="#infomatrix">InfoMatrix</a> <sup>2</sup></td>
<td><a href="#interpod">Interpod</a> <sup>2</sup></td>
<td><a href="#ilike">iLike</a> <sup>2</sup></td>
</tr><tr>
<td><a href="#jbox">jBox</a> <sup>2</sup></td>
<td><a href="#kiss">kiss</a> <sup>2</sup></td>
<td><a href="#newmetal">NewMetal</a> <sup>4</sup></td>
<td><a href="#pi">PI</a> <sup>2</sup></td>
<td><a href="#radius">radius</a> <sup>2</sup></td>
</tr><tr>
<td><a href="#retrotape">retroTape</a> <sup>2</sup></td>
<td><a href="#silver320">silver320</a> <sup>4</sup></td>
<td><a href="#sliders">Sliders</a> <sup>2</sup></td>
<td><a href="#smart">smart</a> <sup>3</sup></td>
<td><a href="#smooth">smooth</a> <sup>2</sup></td>
</tr><tr>
<td><a href="#sugar">sugar</a> <sup>2</sup></td>
<td><a href="#xl">XL</a> <sup>3</sup></td>
<td><a href="#darklines--strictfuze">dark_lines / strict_fuze</a> <sup>3</sup></td>
<td><a href="#colour-on-dark">Colour on Dark</a> <sup>9</sup></td>
<td><a href="#c-series">C series</a> <sup>5</sup></td>
</tr><tr>
<td><a href="#stone--gold">Stone / Gold</a> <sup>3</sup></td>
<td><a href="#colours">Colours</a> <sup>4</sup></td>
</tr></table>

---

### Cabbie

*by Multiple authors*

[![cabbiev3](compare/wps_screenshots/cabbiev3.png)](compare/wps_screenshots/cabbiev3.png)

**Variants:** [CabbieClassic](compare/ref_screenshots/CabbieClassic.png) &nbsp;·&nbsp; [cabbiev2++](compare/ref_screenshots/cabbiev2++.png) &nbsp;·&nbsp; [cabbiev21mod](compare/ref_screenshots/cabbiev21mod.png) &nbsp;·&nbsp; [CabbieV3mod](compare/wps_screenshots/CabbieV3mod.png) &nbsp;·&nbsp; [cabbiev4](compare/ref_screenshots/cabbiev4.png) &nbsp;·&nbsp; [CabbieV6B](compare/ref_screenshots/CabbieV6B.png) &nbsp;·&nbsp; [cabbiev6g](compare/ref_screenshots/cabbiev6g.png) &nbsp;·&nbsp; [cabbiev6r](compare/ref_screenshots/cabbiev6r.png) &nbsp;·&nbsp; [CabbieV7A2](compare/ref_screenshots/CabbieV7A2.png) &nbsp;·&nbsp; [cabbieV7B](compare/ref_screenshots/cabbieV7B.png) &nbsp;·&nbsp; [CabbieV7BW](compare/ref_screenshots/CabbieV7BW.png) &nbsp;·&nbsp; [cabbieV7G](compare/ref_screenshots/cabbieV7G.png) &nbsp;·&nbsp; [cabbieV7H](compare/ref_screenshots/cabbieV7H.png) &nbsp;·&nbsp; [cabbieV7PB](compare/ref_screenshots/cabbieV7PB.png) &nbsp;·&nbsp; [cabbieV7Y](compare/ref_screenshots/cabbieV7Y.png) &nbsp;·&nbsp; [CabbieV8W](compare/ref_screenshots/CabbieV8W.png) &nbsp;·&nbsp; [cabbieV8G](compare/ref_screenshots/cabbieV8G.png) &nbsp;·&nbsp; [cabbieV8R](compare/ref_screenshots/cabbieV8R.png) &nbsp;·&nbsp; [CabbieV9ZB](compare/ref_screenshots/CabbieV9ZB.png)

---

### DGT

*by P Poorten*

[![DGT bamboo](compare/ref_screenshots/DGT bamboo.png)](compare/ref_screenshots/DGT bamboo.png)

**Variants:** [DGT anemone](compare/ref_screenshots/DGT anemone.png) &nbsp;·&nbsp; [DGT blue anemone](compare/ref_screenshots/DGT blue anemone.png) &nbsp;·&nbsp; [DGT blue leaf](compare/ref_screenshots/DGT blue leaf.png) &nbsp;·&nbsp; [DGT bridge](compare/ref_screenshots/DGT bridge.png) &nbsp;·&nbsp; [DGT curled leaf](compare/ref_screenshots/DGT curled leaf.png) &nbsp;·&nbsp; [DGT deep](compare/ref_screenshots/DGT deep.png) &nbsp;·&nbsp; [DGT desert](compare/ref_screenshots/DGT desert.png) &nbsp;·&nbsp; [DGT forest](compare/ref_screenshots/DGT forest.png) &nbsp;·&nbsp; [DGT infinity](compare/ref_screenshots/DGT infinity.png) &nbsp;·&nbsp; [DGT leaf](compare/ref_screenshots/DGT leaf.png) &nbsp;·&nbsp; [DGT oak](compare/ref_screenshots/DGT oak.png) &nbsp;·&nbsp; [DGT orange](compare/ref_screenshots/DGT orange.png) &nbsp;·&nbsp; [DGT pebble](compare/ref_screenshots/DGT pebble.png) &nbsp;·&nbsp; [DGT red anemone](compare/ref_screenshots/DGT red anemone.png) &nbsp;·&nbsp; [DGT red leaves](compare/wps_screenshots/DGT red leaves.png) &nbsp;·&nbsp; [DGT river](compare/ref_screenshots/DGT river.png) &nbsp;·&nbsp; [DGT soft coral](compare/ref_screenshots/DGT soft coral.png) &nbsp;·&nbsp; [DGT vista](compare/ref_screenshots/DGT vista.png)

---

### Googley Classic

[![Googley-Classic-Blue](compare/ref_screenshots/Googley-Classic-Blue.png)](compare/ref_screenshots/Googley-Classic-Blue.png)

**Variants:** [Googley-Classic-Clippy](compare/ref_screenshots/Googley-Classic-Clippy.png) &nbsp;·&nbsp; [Googley-Classic-Green](compare/ref_screenshots/Googley-Classic-Green.png) &nbsp;·&nbsp; [Googley-Classic-Lime](compare/ref_screenshots/Googley-Classic-Lime.png) &nbsp;·&nbsp; [Googley-Classic-Orange](compare/ref_screenshots/Googley-Classic-Orange.png) &nbsp;·&nbsp; [Googley-Classic-Scarlet](compare/ref_screenshots/Googley-Classic-Scarlet.png) &nbsp;·&nbsp; [Googley-Classic-Storm](compare/ref_screenshots/Googley-Classic-Storm.png)

---

### NewCatcher

*by P Poorten*

[![NewCatcherBlack](compare/ref_screenshots/NewCatcherBlack.png)](compare/ref_screenshots/NewCatcherBlack.png)

**Variants:** [NewCatcherBA](compare/ref_screenshots/NewCatcherBA.png) &nbsp;·&nbsp; [NewCatcherBB](compare/ref_screenshots/NewCatcherBB.png) &nbsp;·&nbsp; [NewCatcherBG](compare/ref_screenshots/NewCatcherBG.png) &nbsp;·&nbsp; [NewCatcherRB](compare/ref_screenshots/NewCatcherRB.png) &nbsp;·&nbsp; [NewCatcherWB](compare/ref_screenshots/NewCatcherWB.png) &nbsp;·&nbsp; [NewCatcherWG](compare/ref_screenshots/NewCatcherWG.png) &nbsp;·&nbsp; [NewCatcherWP](compare/ref_screenshots/NewCatcherWP.png) &nbsp;·&nbsp; [NewCatcherWR](compare/ref_screenshots/NewCatcherWR.png) &nbsp;·&nbsp; [NewCatcherWT](compare/ref_screenshots/NewCatcherWT.png)

---

### newClix

*by Humberto Santana*

[![newClix-19-blueGlass](compare/ref_screenshots/newClix-19-blueGlass.png)](compare/ref_screenshots/newClix-19-blueGlass.png)

**Variants:** [newClix-12-crashedMetal](compare/wps_screenshots/newClix-12-crashedMetal.png) &nbsp;·&nbsp; [newClix-13-fireShine](compare/ref_screenshots/newClix-13-fireShine.png) &nbsp;·&nbsp; [newClix-14-texturedSteel](compare/ref_screenshots/newClix-14-texturedSteel.png) &nbsp;·&nbsp; [newClix-15-yellowMesh](compare/ref_screenshots/newClix-15-yellowMesh.png) &nbsp;·&nbsp; [newClix-16-redSomething](compare/ref_screenshots/newClix-16-redSomething.png) &nbsp;·&nbsp; [newClix-17-greenRings](compare/ref_screenshots/newClix-17-greenRings.png) &nbsp;·&nbsp; [newClix-18-frozenGrey](compare/ref_screenshots/newClix-18-frozenGrey.png)

---

### OneBit / ONE_BIT

[![OneBit_VFD](compare/ref_screenshots/OneBit_VFD.png)](compare/ref_screenshots/OneBit_VFD.png)

**Variants:** [OneBit_VFD2](compare/ref_screenshots/OneBit_VFD2.png) &nbsp;·&nbsp; [OneBit_VFD_ALT](compare/ref_screenshots/OneBit_VFD_ALT.png) &nbsp;·&nbsp; [One_Bit_VFD](compare/ref_screenshots/One_Bit_VFD.png) &nbsp;·&nbsp; [ONE_BIT_B_VFD](compare/wps_screenshots/ONE_BIT_B_VFD.png) &nbsp;·&nbsp; [ONE_BIT_DOJ_VFD](compare/ref_screenshots/ONE_BIT_DOJ_VFD.png) &nbsp;·&nbsp; [ONE_BIT_GP_VFD](compare/ref_screenshots/ONE_BIT_GP_VFD.png) &nbsp;·&nbsp; [ONE_BIT_Hal-9000_VFD](compare/ref_screenshots/ONE_BIT_Hal-9000_VFD.png) &nbsp;·&nbsp; [ONE_BIT_OP_VFD](compare/ref_screenshots/ONE_BIT_OP_VFD.png) &nbsp;·&nbsp; [ONE_BIT_PG_VFD](compare/ref_screenshots/ONE_BIT_PG_VFD.png) &nbsp;·&nbsp; [ONE_BIT_PO_VFD](compare/ref_screenshots/ONE_BIT_PO_VFD.png) &nbsp;·&nbsp; [ONE_BIT_TO_VFD](compare/ref_screenshots/ONE_BIT_TO_VFD.png) &nbsp;·&nbsp; [OneBitMono](compare/ref_screenshots/OneBitMono.png) &nbsp;·&nbsp; [OneBitMono2](compare/ref_screenshots/OneBitMono2.png) &nbsp;·&nbsp; [OneBit_OLED](compare/ref_screenshots/OneBit_OLED.png) &nbsp;·&nbsp; [OneBit_RED_VFD](compare/ref_screenshots/OneBit_RED_VFD.png) &nbsp;·&nbsp; [OneBit_GEIGER](compare/ref_screenshots/OneBit_GEIGER.png) &nbsp;·&nbsp; [OneBit_iRiver](compare/ref_screenshots/OneBit_iRiver.png) &nbsp;·&nbsp; [OneBit_TRYPOD](compare/ref_screenshots/OneBit_TRYPOD.png) &nbsp;·&nbsp; [OneBit_TRYPOD_2](compare/ref_screenshots/OneBit_TRYPOD_2.png) &nbsp;·&nbsp; [OneBit_TRYPOD_ALT](compare/ref_screenshots/OneBit_TRYPOD_ALT.png)

---

### photoSkins

*by Humberto Santana*

[![photoSkins-blue](compare/ref_screenshots/photoSkins-blue.png)](compare/ref_screenshots/photoSkins-blue.png)

**Variants:** [photoSkins-bass](compare/ref_screenshots/photoSkins-bass.png) &nbsp;·&nbsp; [photoSkins-blue2](compare/ref_screenshots/photoSkins-blue2.png) &nbsp;·&nbsp; [photoSkins-blue3](compare/ref_screenshots/photoSkins-blue3.png) &nbsp;·&nbsp; [photoSkins-circuit](compare/ref_screenshots/photoSkins-circuit.png) &nbsp;·&nbsp; [photoSkins-green](compare/ref_screenshots/photoSkins-green.png) &nbsp;·&nbsp; [photoSkins-grey](compare/ref_screenshots/photoSkins-grey.png) &nbsp;·&nbsp; [photoSkins-orange](compare/ref_screenshots/photoSkins-orange.png) &nbsp;·&nbsp; [photoSkins-red](compare/ref_screenshots/photoSkins-red.png) &nbsp;·&nbsp; [photoSkins-redVinyl](compare/ref_screenshots/photoSkins-redVinyl.png) &nbsp;·&nbsp; [photoSkins-road](compare/ref_screenshots/photoSkins-road.png) &nbsp;·&nbsp; [photoSkins-tiger](compare/ref_screenshots/photoSkins-tiger.png) &nbsp;·&nbsp; [photoSkins-vinyl](compare/ref_screenshots/photoSkins-vinyl.png) &nbsp;·&nbsp; [photoSkins-yellow](compare/ref_screenshots/photoSkins-yellow.png)

---

### SNARTY / SNAZZ

[![SNAZZ](compare/ref_screenshots/SNAZZ.png)](compare/ref_screenshots/SNAZZ.png)

**Variants:** [SNARTY](compare/ref_screenshots/SNARTY.png) &nbsp;·&nbsp; [SnartyJPMod](compare/ref_screenshots/SnartyJPMod.png) &nbsp;·&nbsp; [SNARTX](compare/ref_screenshots/SNARTX.png) &nbsp;·&nbsp; [SNARTYGREY](compare/ref_screenshots/SNARTYGREY.png) &nbsp;·&nbsp; [SNARTYINTER](compare/ref_screenshots/SNARTYINTER.png) &nbsp;·&nbsp; [SNARTYMONO](compare/ref_screenshots/SNARTYMONO.png) &nbsp;·&nbsp; [SNARTYNEON](compare/ref_screenshots/SNARTYNEON.png) &nbsp;·&nbsp; [SNAZZA](compare/ref_screenshots/SNAZZA.png) &nbsp;·&nbsp; [SNAZZ2](compare/ref_screenshots/SNAZZ2.png) &nbsp;·&nbsp; [SNAZZ3](compare/ref_screenshots/SNAZZ3.png) &nbsp;·&nbsp; [SNAZZ3_i18n](compare/ref_screenshots/SNAZZ3_i18n.png) &nbsp;·&nbsp; [SNAZZPKT](compare/ref_screenshots/SNAZZPKT.png) &nbsp;·&nbsp; [SNAZZY](compare/ref_screenshots/SNAZZY.png) &nbsp;·&nbsp; [SNAZx90](compare/wps_screenshots/SNAZx90.png) &nbsp;·&nbsp; [SPAZZ](compare/ref_screenshots/SPAZZ.png)

---

### Slatey / SlateyPod

*by P Poorten*

[![Slatey](compare/ref_screenshots/Slatey.png)](compare/ref_screenshots/Slatey.png)

**Variants:** [Slatey2](compare/ref_screenshots/Slatey2.png) &nbsp;·&nbsp; [Slatey3](compare/ref_screenshots/Slatey3.png) &nbsp;·&nbsp; [Slatey4](compare/ref_screenshots/Slatey4.png) &nbsp;·&nbsp; [Slatey5](compare/ref_screenshots/Slatey5.png) &nbsp;·&nbsp; [SlateyPod](compare/ref_screenshots/SlateyPod.png) &nbsp;·&nbsp; [SlateyPod2](compare/ref_screenshots/SlateyPod2.png) &nbsp;·&nbsp; [SlateyPod3](compare/ref_screenshots/SlateyPod3.png) &nbsp;·&nbsp; [SlateyPod4](compare/ref_screenshots/SlateyPod4.png) &nbsp;·&nbsp; [SlateyPod5](compare/ref_screenshots/SlateyPod5.png)

---

### Snowoasis / Carlos Pixel

*by Carlos Pixel*

[![Snowoasis_Y1](compare/wps_screenshots/Snowoasis_Y1.png)](compare/wps_screenshots/Snowoasis_Y1.png)

**Variants:** [Snowoasis_Y1_DARK](compare/wps_screenshots/Snowoasis_Y1_DARK.png) &nbsp;·&nbsp; [Snowoasis_Y1_Sports](compare/wps_screenshots/Snowoasis_Y1_Sports.png) &nbsp;·&nbsp; [Vintage_Cassette](compare/ref_screenshots/Vintage_Cassette.png) &nbsp;·&nbsp; [Walkman_Sports](compare/ref_screenshots/Walkman_Sports.png)

---

### FP Travel

[![FP_London](compare/ref_screenshots/FP_London.png)](compare/ref_screenshots/FP_London.png)

**Variants:** [FP_2020C](compare/ref_screenshots/FP_2020C.png) &nbsp;·&nbsp; [FP_Chicago](compare/ref_screenshots/FP_Chicago.png) &nbsp;·&nbsp; [FP_GoldenLandscape](compare/ref_screenshots/FP_GoldenLandscape.png) &nbsp;·&nbsp; [FP_London2](compare/ref_screenshots/FP_London2.png) &nbsp;·&nbsp; [FP_Paris](compare/ref_screenshots/FP_Paris.png) &nbsp;·&nbsp; [FP_Shanghai](compare/ref_screenshots/FP_Shanghai.png) &nbsp;·&nbsp; [FP_Wave2](compare/ref_screenshots/FP_Wave2.png)

---

### AF

*by AsusFreak*

[![AF_Black](compare/ref_screenshots/AF_Black.png)](compare/ref_screenshots/AF_Black.png)

**Variants:** [AF_Flow](compare/ref_screenshots/AF_Flow.png) &nbsp;·&nbsp; [AF_iAudio7](compare/ref_screenshots/AF_iAudio7.png) &nbsp;·&nbsp; [AF_Metal](compare/ref_screenshots/AF_Metal.png) &nbsp;·&nbsp; [AF_Remote](compare/ref_screenshots/AF_Remote.png) &nbsp;·&nbsp; [AF_Sand](compare/ref_screenshots/AF_Sand.png) &nbsp;·&nbsp; [AF_Satin](compare/ref_screenshots/AF_Satin.png) &nbsp;·&nbsp; [AF_Squeeze](compare/ref_screenshots/AF_Squeeze.png) &nbsp;·&nbsp; [AF_Wood](compare/ref_screenshots/AF_Wood.png)

---

### ARTin

*by ollik*

[![ARTinBlue](compare/ref_screenshots/ARTinBlue.png)](compare/ref_screenshots/ARTinBlue.png)

**Variants:** [ARTinGreen](compare/ref_screenshots/ARTinGreen.png) &nbsp;·&nbsp; [ARTinRed](compare/ref_screenshots/ARTinRed.png) &nbsp;·&nbsp; [ARTinSilver](compare/ref_screenshots/ARTinSilver.png)

---

### Ash

[![Ash](compare/ref_screenshots/Ash.png)](compare/ref_screenshots/Ash.png)

**Variants:** [Ash2](compare/ref_screenshots/Ash2.png) &nbsp;·&nbsp; [Ash3](compare/ref_screenshots/Ash3.png) &nbsp;·&nbsp; [Ash4](compare/ref_screenshots/Ash4.png) &nbsp;·&nbsp; [Ash5](compare/ref_screenshots/Ash5.png)

---

### Eight

*by @geniscope*

[![EightV1.2A](compare/ref_screenshots/EightV1.2A.png)](compare/ref_screenshots/EightV1.2A.png)

**Variants:** [Eight](compare/ref_screenshots/Eight.png) &nbsp;·&nbsp; [EightV1.1](compare/wps_screenshots/EightV1.1.png) &nbsp;·&nbsp; [EightV1.2B](compare/ref_screenshots/EightV1.2B.png) &nbsp;·&nbsp; [EightV1.2C](compare/ref_screenshots/EightV1.2C.png) &nbsp;·&nbsp; [EightV1.2D](compare/ref_screenshots/EightV1.2D.png) &nbsp;·&nbsp; [EightV1.2E](compare/ref_screenshots/EightV1.2E.png)

---

### Glow

[![blue_glow_v2](compare/ref_screenshots/blue_glow_v2.png)](compare/ref_screenshots/blue_glow_v2.png)

**Variants:** [green_glow](compare/ref_screenshots/green_glow.png) &nbsp;·&nbsp; [orange_glow_v2](compare/ref_screenshots/orange_glow_v2.png) &nbsp;·&nbsp; [purple_glow_v3](compare/ref_screenshots/purple_glow_v3.png) &nbsp;·&nbsp; [red_glow_v3](compare/ref_screenshots/red_glow_v3.png) &nbsp;·&nbsp; [poanyc_blue](compare/ref_screenshots/poanyc_blue.png)

---

### GreyT

*by P Poorten*

[![Greyt](compare/ref_screenshots/Greyt.png)](compare/ref_screenshots/Greyt.png)

**Variants:** [Greyt2](compare/ref_screenshots/Greyt2.png) &nbsp;·&nbsp; [GreyT3](compare/ref_screenshots/GreyT3.png) &nbsp;·&nbsp; [GreyT4](compare/ref_screenshots/GreyT4.png) &nbsp;·&nbsp; [GreyT5](compare/ref_screenshots/GreyT5.png)

---

### HiPod

[![HiPodNextV6](compare/ref_screenshots/HiPodNextV6.png)](compare/ref_screenshots/HiPodNextV6.png)

**Variants:** [HiPodDarkNotNano](compare/ref_screenshots/HiPodDarkNotNano.png) &nbsp;·&nbsp; [HiPodNextNightV6](compare/ref_screenshots/HiPodNextNightV6.png)

---

### iClassic

*by Humberto Santana*

[![iClassic](compare/ref_screenshots/iClassic.png)](compare/ref_screenshots/iClassic.png)

**Variants:** [iClassic_Dark](compare/ref_screenshots/iClassic_Dark.png) &nbsp;·&nbsp; [iClassic-Square](compare/ref_screenshots/iClassic-Square.png) &nbsp;·&nbsp; [iBox](compare/ref_screenshots/iBox.png) &nbsp;·&nbsp; [iFLX](compare/ref_screenshots/iFLX.png) &nbsp;·&nbsp; [iMMXX](compare/ref_screenshots/iMMXX.png) &nbsp;·&nbsp; [iPone](compare/ref_screenshots/iPone.png) &nbsp;·&nbsp; [miXtheme](compare/ref_screenshots/miXtheme.png) &nbsp;·&nbsp; [naranjada](compare/ref_screenshots/naranjada.png)

---

### ipodmod

[![ipodmod](compare/ref_screenshots/ipodmod.png)](compare/ref_screenshots/ipodmod.png)

**Variants:** [ipodmod2](compare/ref_screenshots/ipodmod2.png) &nbsp;·&nbsp; [ipodmod3blk](compare/ref_screenshots/ipodmod3blk.png) &nbsp;·&nbsp; [ipodmod3blkFixed](compare/ref_screenshots/ipodmod3blkFixed.png) &nbsp;·&nbsp; [ipodmodblk](compare/ref_screenshots/ipodmodblk.png)

---

### iris

[![iris](compare/ref_screenshots/iris.png)](compare/ref_screenshots/iris.png)

**Variants:** [iris-dawn](compare/ref_screenshots/iris-dawn.png) &nbsp;·&nbsp; [iris-morning](compare/ref_screenshots/iris-morning.png) &nbsp;·&nbsp; [iris-night](compare/ref_screenshots/iris-night.png)

---

### iPod-reFresh

*by dr3am.r*

[![iPod-reFresh-one](compare/ref_screenshots/iPod-reFresh-one.png)](compare/ref_screenshots/iPod-reFresh-one.png)

**Variants:** [iPod-reFresh-two](compare/ref_screenshots/iPod-reFresh-two.png) &nbsp;·&nbsp; [iPod-reFresh-three](compare/ref_screenshots/iPod-reFresh-three.png) &nbsp;·&nbsp; [iPod-reFresh-four](compare/ref_screenshots/iPod-reFresh-four.png)

---

### iRB / iVideo

*by Humberto Santana*

[![iRB_Classic](compare/ref_screenshots/iRB_Classic.png)](compare/ref_screenshots/iRB_Classic.png)

**Variants:** [iRB_Modern](compare/ref_screenshots/iRB_Modern.png) &nbsp;·&nbsp; [iRB_Video](compare/ref_screenshots/iRB_Video.png) &nbsp;·&nbsp; [iVideo](compare/ref_screenshots/iVideo.png) &nbsp;·&nbsp; [iVideoDark](compare/ref_screenshots/iVideoDark.png)

---

### kyo-rocked

*by kyote*

[![kyo-rocked](compare/ref_screenshots/kyo-rocked.png)](compare/ref_screenshots/kyo-rocked.png)

**Variants:** [kyo-rocked-blue](compare/wps_screenshots/kyo-rocked-blue.png) &nbsp;·&nbsp; [kyo-rocked-green](compare/ref_screenshots/kyo-rocked-green.png) &nbsp;·&nbsp; [kyo-rocked-orange](compare/ref_screenshots/kyo-rocked-orange.png)

---

### LCARS

[![LCARS](compare/ref_screenshots/LCARS.png)](compare/ref_screenshots/LCARS.png)

**Variants:** [LCARS4](compare/ref_screenshots/LCARS4.png)

---

### MacClassic

*by Billy Blair*

[![MacClassic](compare/ref_screenshots/MacClassic.png)](compare/ref_screenshots/MacClassic.png)

**Variants:** [MacClassic-Dark](compare/wps_screenshots/MacClassic-Dark.png) &nbsp;·&nbsp; [MacClassicCol](compare/ref_screenshots/MacClassicCol.png)

---

### minecraft

*by Mandy-cyber*

[![minecraft-plains](compare/ref_screenshots/minecraft-plains.png)](compare/ref_screenshots/minecraft-plains.png)

**Variants:** [minecraft-cherry](compare/ref_screenshots/minecraft-cherry.png) &nbsp;·&nbsp; [minecraft-nether](compare/ref_screenshots/minecraft-nether.png) &nbsp;·&nbsp; [the-letter](compare/ref_screenshots/the-letter.png)

---

### MiPod

[![MiPod-nfo](compare/ref_screenshots/MiPod-nfo.png)](compare/ref_screenshots/MiPod-nfo.png)

**Variants:** [MiPod-art1st90](compare/ref_screenshots/MiPod-art1st90.png)

---

### Monica G.

*by Monica G.*

[![BACKBONE](compare/ref_screenshots/BACKBONE.png)](compare/ref_screenshots/BACKBONE.png)

**Variants:** [1ST_GEN_REMIX](compare/ref_screenshots/1ST_GEN_REMIX.png) &nbsp;·&nbsp; [BACKBONE_CJK_V8](compare/ref_screenshots/BACKBONE_CJK_V8.png) &nbsp;·&nbsp; [MOTHERBOARD](compare/ref_screenshots/MOTHERBOARD.png) &nbsp;·&nbsp; [Pixel_Computer](compare/ref_screenshots/Pixel_Computer.png) &nbsp;·&nbsp; [Rainbow_Icons](compare/ref_screenshots/Rainbow_Icons.png) &nbsp;·&nbsp; [Wii_menu](compare/ref_screenshots/Wii_menu.png) &nbsp;·&nbsp; [bunnyPod](compare/ref_screenshots/bunnyPod.png) &nbsp;·&nbsp; [crowPod](compare/ref_screenshots/crowPod.png) &nbsp;·&nbsp; [entune_audio](compare/ref_screenshots/entune_audio.png) &nbsp;·&nbsp; [entune_audio_ext_font](compare/ref_screenshots/entune_audio_ext_font.png)

---

### moribund

*by Corey*

[![moribund](compare/ref_screenshots/moribund.png)](compare/ref_screenshots/moribund.png)

**Variants:** [moribund2](compare/ref_screenshots/moribund2.png)

---

### Mountain

[![Mountain](compare/ref_screenshots/Mountain.png)](compare/ref_screenshots/Mountain.png)

**Variants:** [Mountain-Fog](compare/ref_screenshots/Mountain-Fog.png)

---

### Neon / NeonGrey

[![Neon](compare/ref_screenshots/Neon.png)](compare/ref_screenshots/Neon.png)

**Variants:** [Neon2](compare/ref_screenshots/Neon2.png) &nbsp;·&nbsp; [Neon3](compare/ref_screenshots/Neon3.png) &nbsp;·&nbsp; [NeonGrey](compare/ref_screenshots/NeonGrey.png) &nbsp;·&nbsp; [NeonGrey2](compare/ref_screenshots/NeonGrey2.png) &nbsp;·&nbsp; [NeonGreyMOD](compare/ref_screenshots/NeonGreyMOD.png)

---

### Obsede'

[![Obsede'](compare/ref_screenshots/Obsede'.png)](compare/ref_screenshots/Obsede'.png)

**Variants:** [Obsede' 2](compare/ref_screenshots/Obsede' 2.png) &nbsp;·&nbsp; [Obsede' minimal](compare/ref_screenshots/Obsede' minimal.png)

---

### Phil Dennison

*by Phil Dennison*

[![teppop](compare/ref_screenshots/teppop.png)](compare/ref_screenshots/teppop.png)

**Variants:** [emandem](compare/ref_screenshots/emandem.png) &nbsp;·&nbsp; [poppet](compare/ref_screenshots/poppet.png) &nbsp;·&nbsp; [poppetaa](compare/ref_screenshots/poppetaa.png) &nbsp;·&nbsp; [revel](compare/ref_screenshots/revel.png) &nbsp;·&nbsp; [teppopaa](compare/ref_screenshots/teppopaa.png)

---

### Air

*by Gabriel Rosenthal / P Poorten*

[![AirWhite](compare/ref_screenshots/AirWhite.png)](compare/ref_screenshots/AirWhite.png)

**Variants:** [air](compare/ref_screenshots/air.png) &nbsp;·&nbsp; [AirBlack](compare/ref_screenshots/AirBlack.png) &nbsp;·&nbsp; [AirTurquoise](compare/wps_screenshots/AirTurquoise.png) &nbsp;·&nbsp; [airyellow](compare/ref_screenshots/airyellow.png) &nbsp;·&nbsp; [AirBlack2](compare/ref_screenshots/AirBlack2.png) &nbsp;·&nbsp; [AirBroken2](compare/ref_screenshots/AirBroken2.png) &nbsp;·&nbsp; [AirGreen](compare/ref_screenshots/AirGreen.png) &nbsp;·&nbsp; [AirWhite2](compare/ref_screenshots/AirWhite2.png) &nbsp;·&nbsp; [AirYellow2](compare/ref_screenshots/AirYellow2.png)

---

### Redux

*by Justin Fite*

[![redux](compare/ref_screenshots/redux.png)](compare/ref_screenshots/redux.png)

**Variants:** [redux-m3k](compare/ref_screenshots/redux-m3k.png) &nbsp;·&nbsp; [ReduxReduxBlue](compare/ref_screenshots/ReduxReduxBlue.png) &nbsp;·&nbsp; [ReduxReduxColour](compare/ref_screenshots/ReduxReduxColour.png) &nbsp;·&nbsp; [ReduxReduxGreen](compare/ref_screenshots/ReduxReduxGreen.png) &nbsp;·&nbsp; [ReduxReduxGreen2](compare/ref_screenshots/ReduxReduxGreen2.png) &nbsp;·&nbsp; [ReduxReduxOrange](compare/ref_screenshots/ReduxReduxOrange.png) &nbsp;·&nbsp; [ReduxReduxOrange2](compare/ref_screenshots/ReduxReduxOrange2.png) &nbsp;·&nbsp; [digitalRedux](compare/ref_screenshots/digitalRedux.png) &nbsp;·&nbsp; [digitalReduxDetox](compare/ref_screenshots/digitalReduxDetox.png)

---

### Rhombic

*by P Poorten*

[![Rhombic-Gold](compare/ref_screenshots/Rhombic-Gold.png)](compare/ref_screenshots/Rhombic-Gold.png)

**Variants:** [Rhombic-Green](compare/ref_screenshots/Rhombic-Green.png) &nbsp;·&nbsp; [Rhombic-Red](compare/ref_screenshots/Rhombic-Red.png)

---

### Rockboxed / RBx

[![Rockboxed](compare/ref_screenshots/Rockboxed.png)](compare/ref_screenshots/Rockboxed.png)

**Variants:** [Rockboxed_plus](compare/ref_screenshots/Rockboxed_plus.png) &nbsp;·&nbsp; [Rockbox Modern](compare/ref_screenshots/Rockbox Modern.png) &nbsp;·&nbsp; [RockboxPlay](compare/ref_screenshots/RockboxPlay.png) &nbsp;·&nbsp; [RockDSi](compare/ref_screenshots/RockDSi.png) &nbsp;·&nbsp; [RBx](compare/ref_screenshots/RBx.png) &nbsp;·&nbsp; [RBxb](compare/ref_screenshots/RBxb.png)

---

### Rockster

*by Thanos Tsakiris*

[![Rockster](compare/ref_screenshots/Rockster.png)](compare/ref_screenshots/Rockster.png)

**Variants:** [RocksterBlue](compare/wps_screenshots/RocksterBlue.png) &nbsp;·&nbsp; [RocksterGreen](compare/wps_screenshots/RocksterGreen.png) &nbsp;·&nbsp; [BeoBox](compare/ref_screenshots/BeoBox.png) &nbsp;·&nbsp; [Azure](compare/ref_screenshots/Azure.png)

---

### Romanetto

*by Roman Stedronsky*

[![Romanetto](compare/ref_screenshots/Romanetto.png)](compare/ref_screenshots/Romanetto.png)

**Variants:** [Romanettog](compare/wps_screenshots/Romanettog.png) &nbsp;·&nbsp; [Romanettor](compare/ref_screenshots/Romanettor.png)

---

### TwoForty

[![TwoForty](compare/ref_screenshots/TwoForty.png)](compare/ref_screenshots/TwoForty.png)

**Variants:** [TwoForty2](compare/ref_screenshots/TwoForty2.png) &nbsp;·&nbsp; [TwoForty2a](compare/ref_screenshots/TwoForty2a.png) &nbsp;·&nbsp; [TwoForty3](compare/ref_screenshots/TwoForty3.png) &nbsp;·&nbsp; [TwoForty4](compare/ref_screenshots/TwoForty4.png)

---

### Widepod / Wide

[![Widepod](compare/ref_screenshots/Widepod.png)](compare/ref_screenshots/Widepod.png)

**Variants:** [Widepod 2](compare/ref_screenshots/Widepod 2.png) &nbsp;·&nbsp; [Widenight](compare/ref_screenshots/Widenight.png) &nbsp;·&nbsp; [Widescreen](compare/ref_screenshots/Widescreen.png)

---

### win95

[![win95](compare/ref_screenshots/win95.png)](compare/ref_screenshots/win95.png)

**Variants:** [win95_wide](compare/ref_screenshots/win95_wide.png)

---

### adwaitapod

[![adwaitapod](compare/ref_screenshots/adwaitapod.png)](compare/ref_screenshots/adwaitapod.png)

**Variants:** [adwaitapod_simplified](compare/ref_screenshots/adwaitapod_simplified.png) &nbsp;·&nbsp; [adwaitapod_dark](compare/ref_screenshots/adwaitapod_dark.png) &nbsp;·&nbsp; [adwaitapod_dark_simplified](compare/ref_screenshots/adwaitapod_dark_simplified.png) &nbsp;·&nbsp; [adwaitapod_dark_simplified_arcticons](compare/ref_screenshots/adwaitapod_dark_simplified_arcticons.png)

---

### alternative

[![alternative](compare/ref_screenshots/alternative.png)](compare/ref_screenshots/alternative.png)

**Variants:** [alternative2](compare/ref_screenshots/alternative2.png) &nbsp;·&nbsp; [alternative2p](compare/ref_screenshots/alternative2p.png) &nbsp;·&nbsp; [alternative2r](compare/ref_screenshots/alternative2r.png)

---

### amarok

[![amarok](compare/ref_screenshots/amarok.png)](compare/ref_screenshots/amarok.png)

**Variants:** [amarok_lite](compare/ref_screenshots/amarok_lite.png) &nbsp;·&nbsp; [amarok_plus](compare/ref_screenshots/amarok_plus.png) &nbsp;·&nbsp; [amarok_plus2](compare/ref_screenshots/amarok_plus2.png) &nbsp;·&nbsp; [amarok_plus4](compare/ref_screenshots/amarok_plus4.png)

---

### Aero

[![Aero](compare/ref_screenshots/Aero.png)](compare/ref_screenshots/Aero.png)

**Variants:** [AeroG](compare/ref_screenshots/AeroG.png) &nbsp;·&nbsp; [AeroY](compare/ref_screenshots/AeroY.png)

---

### breezepod

[![breezepod_light](compare/ref_screenshots/breezepod_light.png)](compare/ref_screenshots/breezepod_light.png)

**Variants:** [breezepod_dark](compare/ref_screenshots/breezepod_dark.png)

---

### carbon_plus

[![carbon_plus](compare/ref_screenshots/carbon_plus.png)](compare/ref_screenshots/carbon_plus.png)

**Variants:** [carbon_plus_A](compare/ref_screenshots/carbon_plus_A.png) &nbsp;·&nbsp; [carbon_plus_BigAA_unicode_bright](compare/ref_screenshots/carbon_plus_BigAA_unicode_bright.png) &nbsp;·&nbsp; [carbon_plus_BigAA_unicode_dark](compare/ref_screenshots/carbon_plus_BigAA_unicode_dark.png)

---

### cni

*by G. Dicky Cheezums III*

[![cni_silver](compare/ref_screenshots/cni_silver.png)](compare/ref_screenshots/cni_silver.png)

**Variants:** [cni_aquamarine](compare/ref_screenshots/cni_aquamarine.png) &nbsp;·&nbsp; [cni_bluesheen](compare/ref_screenshots/cni_bluesheen.png) &nbsp;·&nbsp; [cni_copper](compare/ref_screenshots/cni_copper.png) &nbsp;·&nbsp; [cni_goldenbrown](compare/ref_screenshots/cni_goldenbrown.png) &nbsp;·&nbsp; [cni_greenzo](compare/ref_screenshots/cni_greenzo.png) &nbsp;·&nbsp; [cni_peaches](compare/ref_screenshots/cni_peaches.png) &nbsp;·&nbsp; [cni_strawberriesandcream](compare/wps_screenshots/cni_strawberriesandcream.png)

---

### dolcemente

[![dolcemente](compare/ref_screenshots/dolcemente.png)](compare/ref_screenshots/dolcemente.png)

**Variants:** [dolcemente2](compare/ref_screenshots/dolcemente2.png)

---

### dst

[![dst](compare/ref_screenshots/dst.png)](compare/ref_screenshots/dst.png)

**Variants:** [dst_dark](compare/ref_screenshots/dst_dark.png)

---

### Epilogue

[![Epilogue](compare/ref_screenshots/Epilogue.png)](compare/ref_screenshots/Epilogue.png)

**Variants:** [EpilogueRemix](compare/ref_screenshots/EpilogueRemix.png)

---

### Exit

[![Exit](compare/ref_screenshots/Exit.png)](compare/ref_screenshots/Exit.png)

**Variants:** [Exit2](compare/ref_screenshots/Exit2.png)

---

### FreshOS

[![FreshOS](compare/ref_screenshots/FreshOS.png)](compare/ref_screenshots/FreshOS.png)

**Variants:** [FreshOS-Light](compare/ref_screenshots/FreshOS-Light.png)

---

### FrostBox

*by P Poorten*

[![FrostBoxV2](compare/ref_screenshots/FrostBoxV2.png)](compare/ref_screenshots/FrostBoxV2.png)

**Variants:** [FrostBoxV2Green](compare/ref_screenshots/FrostBoxV2Green.png) &nbsp;·&nbsp; [FrostBoxV2Purple](compare/ref_screenshots/FrostBoxV2Purple.png) &nbsp;·&nbsp; [FrostBoxV2Red](compare/ref_screenshots/FrostBoxV2Red.png)

---

### Glassy / Quilt

*by Alex Vanderpol*

[![Glassy Blue](compare/ref_screenshots/Glassy Blue.png)](compare/ref_screenshots/Glassy Blue.png)

**Variants:** [GlassyChocolate](compare/ref_screenshots/GlassyChocolate.png) &nbsp;·&nbsp; [GlassyCircuit](compare/ref_screenshots/GlassyCircuit.png) &nbsp;·&nbsp; [GlassyMulti](compare/ref_screenshots/GlassyMulti.png) &nbsp;·&nbsp; [GlassyPurple](compare/ref_screenshots/GlassyPurple.png) &nbsp;·&nbsp; [Blue Quilt](compare/ref_screenshots/Blue Quilt.png) &nbsp;·&nbsp; [Green Quilt](compare/ref_screenshots/Green Quilt.png) &nbsp;·&nbsp; [Red Quilt](compare/ref_screenshots/Red Quilt.png)

---

### glassnshadows

[![glassnshadowsb](compare/ref_screenshots/glassnshadowsb.png)](compare/ref_screenshots/glassnshadowsb.png)

**Variants:** [glassnshadowsg](compare/ref_screenshots/glassnshadowsg.png) &nbsp;·&nbsp; [glassnshadowso](compare/ref_screenshots/glassnshadowso.png) &nbsp;·&nbsp; [glassnshadowsr](compare/ref_screenshots/glassnshadowsr.png)

---

### grunge

[![grunge](compare/ref_screenshots/grunge.png)](compare/ref_screenshots/grunge.png)

**Variants:** [grunge-tz](compare/ref_screenshots/grunge-tz.png)

---

### Hills

[![Hills](compare/ref_screenshots/Hills.png)](compare/ref_screenshots/Hills.png)

**Variants:** [Hills4](compare/ref_screenshots/Hills4.png)

---

### IBLike

[![IBLike](compare/ref_screenshots/IBLike.png)](compare/ref_screenshots/IBLike.png)

**Variants:** [IBLike2](compare/ref_screenshots/IBLike2.png)

---

### IL

[![IL2](compare/ref_screenshots/IL2.png)](compare/ref_screenshots/IL2.png)

**Variants:** [IL2P](compare/ref_screenshots/IL2P.png)

---

### InfoMatrix

[![InfoMatrix](compare/ref_screenshots/InfoMatrix.png)](compare/ref_screenshots/InfoMatrix.png)

**Variants:** [InfoMatrix_Dark](compare/wps_screenshots/InfoMatrix_Dark.png)

---

### Interpod

[![Interpod](compare/ref_screenshots/Interpod.png)](compare/ref_screenshots/Interpod.png)

**Variants:** [Interpod 2](compare/ref_screenshots/Interpod 2.png)

---

### iLike

[![iLike](compare/ref_screenshots/iLike.png)](compare/ref_screenshots/iLike.png)

**Variants:** [iLike 360 Dark](compare/ref_screenshots/iLike 360 Dark.png)

---

### jBox

[![jBox](compare/ref_screenshots/jBox.png)](compare/ref_screenshots/jBox.png)

**Variants:** [jBox_white](compare/ref_screenshots/jBox_white.png)

---

### kiss

[![kiss](compare/wps_screenshots/kiss.png)](compare/wps_screenshots/kiss.png)

**Variants:** [kissv2](compare/wps_screenshots/kissv2.png)

---

### NewMetal

[![NewMetal7](compare/ref_screenshots/NewMetal7.png)](compare/ref_screenshots/NewMetal7.png)

**Variants:** [NewMetal3](compare/ref_screenshots/NewMetal3.png) &nbsp;·&nbsp; [NewMetal4](compare/ref_screenshots/NewMetal4.png) &nbsp;·&nbsp; [NewMetal7G](compare/ref_screenshots/NewMetal7G.png)

---

### PI

[![PI3](compare/ref_screenshots/PI3.png)](compare/ref_screenshots/PI3.png)

**Variants:** [PI5](compare/ref_screenshots/PI5.png)

---

### radius

[![radius-light](compare/ref_screenshots/radius-light.png)](compare/ref_screenshots/radius-light.png)

**Variants:** [radius-dark](compare/ref_screenshots/radius-dark.png)

---

### retroTape

[![retroTape](compare/ref_screenshots/retroTape.png)](compare/ref_screenshots/retroTape.png)

**Variants:** [retroTapeFixed](compare/ref_screenshots/retroTapeFixed.png)

---

### silver320

[![silverorange320](compare/ref_screenshots/silverorange320.png)](compare/ref_screenshots/silverorange320.png)

**Variants:** [silverblue](compare/ref_screenshots/silverblue.png) &nbsp;·&nbsp; [silvergreen320B](compare/ref_screenshots/silvergreen320B.png) &nbsp;·&nbsp; [silverpurple320](compare/ref_screenshots/silverpurple320.png)

---

### Sliders

[![Sliders](compare/ref_screenshots/Sliders.png)](compare/ref_screenshots/Sliders.png)

**Variants:** [SlidersInv](compare/ref_screenshots/SlidersInv.png)

---

### smart

*by Sorin Costache*

[![smart](compare/ref_screenshots/smart.png)](compare/ref_screenshots/smart.png)

**Variants:** [smartie2](compare/ref_screenshots/smartie2.png) &nbsp;·&nbsp; [analog](compare/ref_screenshots/analog.png)

---

### smooth

[![smooth](compare/ref_screenshots/smooth.png)](compare/ref_screenshots/smooth.png)

**Variants:** [smooth2](compare/ref_screenshots/smooth2.png)

---

### sugar

[![sugarblue](compare/ref_screenshots/sugarblue.png)](compare/ref_screenshots/sugarblue.png)

**Variants:** [sugaryellow](compare/ref_screenshots/sugaryellow.png)

---

### XL

[![XL](compare/ref_screenshots/XL.png)](compare/ref_screenshots/XL.png)

**Variants:** [XLblue](compare/ref_screenshots/XLblue.png) &nbsp;·&nbsp; [XLRed](compare/wps_screenshots/XLRed.png)

---

### dark_lines / strict_fuze

*by Lisivaser*

[![dark_lines](compare/ref_screenshots/dark_lines.png)](compare/ref_screenshots/dark_lines.png)

**Variants:** [dark_lines2](compare/ref_screenshots/dark_lines2.png) &nbsp;·&nbsp; [strict_fuze](compare/ref_screenshots/strict_fuze.png)

---

### Colour on Dark

*by P Poorten*

[![BlueOnBlack](compare/ref_screenshots/BlueOnBlack.png)](compare/ref_screenshots/BlueOnBlack.png)

**Variants:** [BlueOnBlack2C](compare/ref_screenshots/BlueOnBlack2C.png) &nbsp;·&nbsp; [BlueOnBlack2V](compare/ref_screenshots/BlueOnBlack2V.png) &nbsp;·&nbsp; [GreenOnBlack](compare/ref_screenshots/GreenOnBlack.png) &nbsp;·&nbsp; [GreenOnBlack2C](compare/ref_screenshots/GreenOnBlack2C.png) &nbsp;·&nbsp; [GreenOnGreen](compare/ref_screenshots/GreenOnGreen.png) &nbsp;·&nbsp; [GreenOnWhite](compare/ref_screenshots/GreenOnWhite.png) &nbsp;·&nbsp; [OrangeOnBlack](compare/ref_screenshots/OrangeOnBlack.png) &nbsp;·&nbsp; [RedOnWhite](compare/ref_screenshots/RedOnWhite.png)

---

### C series

*by P Poorten*

[![C3](compare/ref_screenshots/C3.png)](compare/ref_screenshots/C3.png)

**Variants:** [C2B](compare/ref_screenshots/C2B.png) &nbsp;·&nbsp; [C5](compare/ref_screenshots/C5.png) &nbsp;·&nbsp; [C6](compare/ref_screenshots/C6.png) &nbsp;·&nbsp; [C8](compare/ref_screenshots/C8.png)

---

### Stone / Gold

*by P Poorten*

[![StoneX](compare/ref_screenshots/StoneX.png)](compare/ref_screenshots/StoneX.png)

**Variants:** [StoneY](compare/ref_screenshots/StoneY.png) &nbsp;·&nbsp; [GoldY](compare/ref_screenshots/GoldY.png)

---

### Colours

*by P Poorten*

[![Colours4](compare/ref_screenshots/Colours4.png)](compare/ref_screenshots/Colours4.png)

**Variants:** [Colours9](compare/ref_screenshots/Colours9.png) &nbsp;·&nbsp; [ColourWabbie](compare/ref_screenshots/ColourWabbie.png) &nbsp;·&nbsp; [sILVERwABBIE](compare/ref_screenshots/sILVERwABBIE.png)

---

## Standalone Themes

*306 themes with no close variants.*

<table>
<tr>
  <td align="center"><a href="compare/ref_screenshots/240.png"><img src="compare/ref_screenshots/240.png" width="200" alt="240"></a><br><sub><b>240</b></sub><br><sub><em>Wesley Clifford</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/AAAudio.png"><img src="compare/ref_screenshots/AAAudio.png" width="200" alt="AAAudio"></a><br><sub><b>AAAudio</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/AAFreak.png"><img src="compare/ref_screenshots/AAFreak.png" width="200" alt="AAFreak"></a><br><sub><b>AAFreak</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/AAPod.png"><img src="compare/ref_screenshots/AAPod.png" width="200" alt="AAPod"></a><br><sub><b>AAPod</b></sub><br><sub><em>Billy Blair</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/AArdvark2.png"><img src="compare/ref_screenshots/AArdvark2.png" width="200" alt="AArdvark2"></a><br><sub><b>AArdvark2</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/AMusicPod.png"><img src="compare/ref_screenshots/AMusicPod.png" width="200" alt="AMusicPod"></a><br><sub><b>AMusicPod</b></sub><br><sub><em>David Barkan</em></sub></td>
  <td align="center"><a href="compare/wps_screenshots/AR-150-2.png"><img src="compare/wps_screenshots/AR-150-2.png" width="200" alt="AR-150-2"></a><br><sub><b>AR-150-2</b></sub><br><sub><em>Vasiliy Kucher</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/AW200.png"><img src="compare/ref_screenshots/AW200.png" width="200" alt="AW200"></a><br><sub><b>AW200</b></sub><br><sub><em>Humberto Santana</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/AW200glass.png"><img src="compare/ref_screenshots/AW200glass.png" width="200" alt="AW200glass"></a><br><sub><b>AW200glass</b></sub><br><sub><em>Humberto Santana</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/AbsoluteBlack320.png"><img src="compare/ref_screenshots/AbsoluteBlack320.png" width="200" alt="AbsoluteBlack320"></a><br><sub><b>AbsoluteBlack320</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Abstraction.png"><img src="compare/ref_screenshots/Abstraction.png" width="200" alt="Abstraction"></a><br><sub><b>Abstraction</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/AluminArt.png"><img src="compare/ref_screenshots/AluminArt.png" width="200" alt="AluminArt"></a><br><sub><b>AluminArt</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Ambiance.png"><img src="compare/ref_screenshots/Ambiance.png" width="200" alt="Ambiance"></a><br><sub><b>Ambiance</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Ambigen.png"><img src="compare/ref_screenshots/Ambigen.png" width="200" alt="Ambigen"></a><br><sub><b>Ambigen</b></sub><br><sub><em>@geniscope http://pavonismons.</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Apl_Inspirat.png"><img src="compare/ref_screenshots/Apl_Inspirat.png" width="200" alt="Apl_Inspirat"></a><br><sub><b>Apl_Inspirat</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/BBL2R.png"><img src="compare/ref_screenshots/BBL2R.png" width="200" alt="BBL2R"></a><br><sub><b>BBL2R</b></sub><br><sub><em>Wilfried Ehrenfeld</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/BONES.png"><img src="compare/ref_screenshots/BONES.png" width="200" alt="BONES"></a><br><sub><b>BONES</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/BP2.png"><img src="compare/ref_screenshots/BP2.png" width="200" alt="BP2"></a><br><sub><b>BP2</b></sub><br><sub><em>Mark Snowden</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Basta.png"><img src="compare/ref_screenshots/Basta.png" width="200" alt="Basta"></a><br><sub><b>Basta</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Beansprout.png"><img src="compare/ref_screenshots/Beansprout.png" width="200" alt="Beansprout"></a><br><sub><b>Beansprout</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Beaumont.png"><img src="compare/ref_screenshots/Beaumont.png" width="200" alt="Beaumont"></a><br><sub><b>Beaumont</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/BigInfo.png"><img src="compare/ref_screenshots/BigInfo.png" width="200" alt="BigInfo"></a><br><sub><b>BigInfo</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/BigInfoAA.png"><img src="compare/ref_screenshots/BigInfoAA.png" width="200" alt="BigInfoAA"></a><br><sub><b>BigInfoAA</b></sub></td>
  <td align="center"><a href="compare/wps_screenshots/Bill V1.png"><img src="compare/wps_screenshots/Bill V1.png" width="200" alt="Bill V1"></a><br><sub><b>Bill V1</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Black N Green.png"><img src="compare/ref_screenshots/Black N Green.png" width="200" alt="Black N Green"></a><br><sub><b>Black N Green</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Black N Red.png"><img src="compare/ref_screenshots/Black N Red.png" width="200" alt="Black N Red"></a><br><sub><b>Black N Red</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/BlackBoard.png"><img src="compare/ref_screenshots/BlackBoard.png" width="200" alt="BlackBoard"></a><br><sub><b>BlackBoard</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/BlackRoad.png"><img src="compare/ref_screenshots/BlackRoad.png" width="200" alt="BlackRoad"></a><br><sub><b>BlackRoad</b></sub><br><sub><em>countach@gmail.com</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/BlacknBlue_Glass2.png"><img src="compare/ref_screenshots/BlacknBlue_Glass2.png" width="200" alt="BlacknBlue_Glass2"></a><br><sub><b>BlacknBlue_Glass2</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/BlacknGreen_Glass2.png"><img src="compare/ref_screenshots/BlacknGreen_Glass2.png" width="200" alt="BlacknGreen_Glass2"></a><br><sub><b>BlacknGreen_Glass2</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/BlueBlackness.png"><img src="compare/ref_screenshots/BlueBlackness.png" width="200" alt="BlueBlackness"></a><br><sub><b>BlueBlackness</b></sub><br><sub><em>Tomasz Kowalczyk</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/BlueRays.png"><img src="compare/ref_screenshots/BlueRays.png" width="200" alt="BlueRays"></a><br><sub><b>BlueRays</b></sub><br><sub><em>Chupon [m.chupon@free.fr]</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/BlueSteel.png"><img src="compare/ref_screenshots/BlueSteel.png" width="200" alt="BlueSteel"></a><br><sub><b>BlueSteel</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/BlueTheme.png"><img src="compare/ref_screenshots/BlueTheme.png" width="200" alt="BlueTheme"></a><br><sub><b>BlueTheme</b></sub><br><sub><em>P Poorten</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Bluet2.png"><img src="compare/ref_screenshots/Bluet2.png" width="200" alt="Bluet2"></a><br><sub><b>Bluet2</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Bookshelf.png"><img src="compare/ref_screenshots/Bookshelf.png" width="200" alt="Bookshelf"></a><br><sub><b>Bookshelf</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Boxagonal.png"><img src="compare/ref_screenshots/Boxagonal.png" width="200" alt="Boxagonal"></a><br><sub><b>Boxagonal</b></sub><br><sub><em>Philip Mourdjis</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/BrassMonkey.png"><img src="compare/ref_screenshots/BrassMonkey.png" width="200" alt="BrassMonkey"></a><br><sub><b>BrassMonkey</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/BrushedGold.png"><img src="compare/ref_screenshots/BrushedGold.png" width="200" alt="BrushedGold"></a><br><sub><b>BrushedGold</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Brushedrobe.png"><img src="compare/ref_screenshots/Brushedrobe.png" width="200" alt="Brushedrobe"></a><br><sub><b>Brushedrobe</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/CassettePod.png"><img src="compare/ref_screenshots/CassettePod.png" width="200" alt="CassettePod"></a><br><sub><b>CassettePod</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/CenterArt.png"><img src="compare/ref_screenshots/CenterArt.png" width="200" alt="CenterArt"></a><br><sub><b>CenterArt</b></sub><br><sub><em>Wesley</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Christmas.png"><img src="compare/ref_screenshots/Christmas.png" width="200" alt="Christmas"></a><br><sub><b>Christmas</b></sub><br><sub><em>Johan Swetzén jswetzen@gmail.c</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Circular.png"><img src="compare/ref_screenshots/Circular.png" width="200" alt="Circular"></a><br><sub><b>Circular</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/wps_screenshots/Classical_Dark.png"><img src="compare/wps_screenshots/Classical_Dark.png" width="200" alt="Classical_Dark"></a><br><sub><b>Classical_Dark</b></sub><br><sub><em>Heinrich Hiemesch</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Clean.png"><img src="compare/ref_screenshots/Clean.png" width="200" alt="Clean"></a><br><sub><b>Clean</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Contours.png"><img src="compare/ref_screenshots/Contours.png" width="200" alt="Contours"></a><br><sub><b>Contours</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Corrosion.png"><img src="compare/ref_screenshots/Corrosion.png" width="200" alt="Corrosion"></a><br><sub><b>Corrosion</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Corruption.png"><img src="compare/ref_screenshots/Corruption.png" width="200" alt="Corruption"></a><br><sub><b>Corruption</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Cover240.png"><img src="compare/ref_screenshots/Cover240.png" width="200" alt="Cover240"></a><br><sub><b>Cover240</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/CrazyBitMono.png"><img src="compare/ref_screenshots/CrazyBitMono.png" width="200" alt="CrazyBitMono"></a><br><sub><b>CrazyBitMono</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Crillum.png"><img src="compare/ref_screenshots/Crillum.png" width="200" alt="Crillum"></a><br><sub><b>Crillum</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/CrillumB.png"><img src="compare/ref_screenshots/CrillumB.png" width="200" alt="CrillumB"></a><br><sub><b>CrillumB</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Crisp.png"><img src="compare/ref_screenshots/Crisp.png" width="200" alt="Crisp"></a><br><sub><b>Crisp</b></sub><br><sub><em>jack yi</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Crunchy.png"><img src="compare/ref_screenshots/Crunchy.png" width="200" alt="Crunchy"></a><br><sub><b>Crunchy</b></sub><br><sub><em>Thomas Pfeifer</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Cuda [Blue].png"><img src="compare/ref_screenshots/Cuda [Blue].png" width="200" alt="Cuda [Blue]"></a><br><sub><b>Cuda [Blue]</b></sub><br><sub><em>michlinux@hotmail.com</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Cuda [Red].png"><img src="compare/ref_screenshots/Cuda [Red].png" width="200" alt="Cuda [Red]"></a><br><sub><b>Cuda [Red]</b></sub><br><sub><em>michlinux@hotmail.com</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Cute.png"><img src="compare/ref_screenshots/Cute.png" width="200" alt="Cute"></a><br><sub><b>Cute</b></sub><br><sub><em>P Poorten</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/DAP-393.png"><img src="compare/ref_screenshots/DAP-393.png" width="200" alt="DAP-393"></a><br><sub><b>DAP-393</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/DancePuffDuo.png"><img src="compare/ref_screenshots/DancePuffDuo.png" width="200" alt="DancePuffDuo"></a><br><sub><b>DancePuffDuo</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Dark_Hack.png"><img src="compare/ref_screenshots/Dark_Hack.png" width="200" alt="Dark_Hack"></a><br><sub><b>Dark_Hack</b></sub><br><sub><em>Alex Mayer</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Darkglass.png"><img src="compare/ref_screenshots/Darkglass.png" width="200" alt="Darkglass"></a><br><sub><b>Darkglass</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Darkness.png"><img src="compare/ref_screenshots/Darkness.png" width="200" alt="Darkness"></a><br><sub><b>Darkness</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/DeBalanced.png"><img src="compare/ref_screenshots/DeBalanced.png" width="200" alt="DeBalanced"></a><br><sub><b>DeBalanced</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Demon.png"><img src="compare/ref_screenshots/Demon.png" width="200" alt="Demon"></a><br><sub><b>Demon</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/DetailText.png"><img src="compare/ref_screenshots/DetailText.png" width="200" alt="DetailText"></a><br><sub><b>DetailText</b></sub><br><sub><em>Rem Leafmoon</em></sub></td>
  <td align="center"><a href="compare/wps_screenshots/DigiCurve - Alpha.png"><img src="compare/wps_screenshots/DigiCurve - Alpha.png" width="200" alt="DigiCurve - Alpha"></a><br><sub><b>DigiCurve - Alpha</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Digital.png"><img src="compare/ref_screenshots/Digital.png" width="200" alt="Digital"></a><br><sub><b>Digital</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Digital2.png"><img src="compare/ref_screenshots/Digital2.png" width="200" alt="Digital2"></a><br><sub><b>Digital2</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/DriveBox.png"><img src="compare/ref_screenshots/DriveBox.png" width="200" alt="DriveBox"></a><br><sub><b>DriveBox</b></sub><br><sub><em>countach@gmail.com</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Drop.png"><img src="compare/ref_screenshots/Drop.png" width="200" alt="Drop"></a><br><sub><b>Drop</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Dusk.png"><img src="compare/ref_screenshots/Dusk.png" width="200" alt="Dusk"></a><br><sub><b>Dusk</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Elem3.png"><img src="compare/ref_screenshots/Elem3.png" width="200" alt="Elem3"></a><br><sub><b>Elem3</b></sub><br><sub><em>Vicente Chung</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/EscapeBoD-black.png"><img src="compare/ref_screenshots/EscapeBoD-black.png" width="200" alt="EscapeBoD-black"></a><br><sub><b>EscapeBoD-black</b></sub><br><sub><em>Leo P.</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/FACT75RB.png"><img src="compare/ref_screenshots/FACT75RB.png" width="200" alt="FACT75RB"></a><br><sub><b>FACT75RB</b></sub><br><sub><em>P Poorten</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/FSM.png"><img src="compare/ref_screenshots/FSM.png" width="200" alt="FSM"></a><br><sub><b>FSM</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/FarbeEin2.png"><img src="compare/ref_screenshots/FarbeEin2.png" width="200" alt="FarbeEin2"></a><br><sub><b>FarbeEin2</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/FleshAndBones.png"><img src="compare/ref_screenshots/FleshAndBones.png" width="200" alt="FleshAndBones"></a><br><sub><b>FleshAndBones</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Flow.png"><img src="compare/ref_screenshots/Flow.png" width="200" alt="Flow"></a><br><sub><b>Flow</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Flowb.png"><img src="compare/ref_screenshots/Flowb.png" width="200" alt="Flowb"></a><br><sub><b>Flowb</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Forest.png"><img src="compare/ref_screenshots/Forest.png" width="200" alt="Forest"></a><br><sub><b>Forest</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Free-State.png"><img src="compare/ref_screenshots/Free-State.png" width="200" alt="Free-State"></a><br><sub><b>Free-State</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Friskys3.png"><img src="compare/ref_screenshots/Friskys3.png" width="200" alt="Friskys3"></a><br><sub><b>Friskys3</b></sub><br><sub><em>M. Loster</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Friskys3B.png"><img src="compare/ref_screenshots/Friskys3B.png" width="200" alt="Friskys3B"></a><br><sub><b>Friskys3B</b></sub><br><sub><em>M. Loster</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Fsc320.png"><img src="compare/ref_screenshots/Fsc320.png" width="200" alt="Fsc320"></a><br><sub><b>Fsc320</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/FullScreen.png"><img src="compare/ref_screenshots/FullScreen.png" width="200" alt="FullScreen"></a><br><sub><b>FullScreen</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/FullTouchD2.png"><img src="compare/ref_screenshots/FullTouchD2.png" width="200" alt="FullTouchD2"></a><br><sub><b>FullTouchD2</b></sub></td>
  <td align="center"><a href="compare/wps_screenshots/FuzeMod.png"><img src="compare/wps_screenshots/FuzeMod.png" width="200" alt="FuzeMod"></a><br><sub><b>FuzeMod</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/FuzeRock.png"><img src="compare/ref_screenshots/FuzeRock.png" width="200" alt="FuzeRock"></a><br><sub><b>FuzeRock</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/FuzeRock+.png"><img src="compare/ref_screenshots/FuzeRock+.png" width="200" alt="FuzeRock+"></a><br><sub><b>FuzeRock+</b></sub><br><sub><em>Terry Dale</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Fuzion+Light.png"><img src="compare/ref_screenshots/Fuzion+Light.png" width="200" alt="Fuzion+Light"></a><br><sub><b>Fuzion+Light</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/GenericBlue.png"><img src="compare/ref_screenshots/GenericBlue.png" width="200" alt="GenericBlue"></a><br><sub><b>GenericBlue</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/GenericGreen.png"><img src="compare/ref_screenshots/GenericGreen.png" width="200" alt="GenericGreen"></a><br><sub><b>GenericGreen</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/GkTxT.png"><img src="compare/ref_screenshots/GkTxT.png" width="200" alt="GkTxT"></a><br><sub><b>GkTxT</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/GkTxTg.png"><img src="compare/ref_screenshots/GkTxTg.png" width="200" alt="GkTxTg"></a><br><sub><b>GkTxTg</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/GoldRush.png"><img src="compare/ref_screenshots/GoldRush.png" width="200" alt="GoldRush"></a><br><sub><b>GoldRush</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Greent2.png"><img src="compare/ref_screenshots/Greent2.png" width="200" alt="Greent2"></a><br><sub><b>Greent2</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/GreyPod.png"><img src="compare/ref_screenshots/GreyPod.png" width="200" alt="GreyPod"></a><br><sub><b>GreyPod</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/GreyPod2.png"><img src="compare/ref_screenshots/GreyPod2.png" width="200" alt="GreyPod2"></a><br><sub><b>GreyPod2</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/GreyPod3.png"><img src="compare/ref_screenshots/GreyPod3.png" width="200" alt="GreyPod3"></a><br><sub><b>GreyPod3</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Grn320.png"><img src="compare/ref_screenshots/Grn320.png" width="200" alt="Grn320"></a><br><sub><b>Grn320</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/GrunEin.png"><img src="compare/ref_screenshots/GrunEin.png" width="200" alt="GrunEin"></a><br><sub><b>GrunEin</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/HandScribbleArt320.png"><img src="compare/ref_screenshots/HandScribbleArt320.png" width="200" alt="HandScribbleArt320"></a><br><sub><b>HandScribbleArt320</b></sub><br><sub><em>George Tsai</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Hazard_Dark.png"><img src="compare/ref_screenshots/Hazard_Dark.png" width="200" alt="Hazard_Dark"></a><br><sub><b>Hazard_Dark</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Hazard_Light.png"><img src="compare/ref_screenshots/Hazard_Light.png" width="200" alt="Hazard_Light"></a><br><sub><b>Hazard_Light</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Horizon.png"><img src="compare/ref_screenshots/Horizon.png" width="200" alt="Horizon"></a><br><sub><b>Horizon</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Housepets.png"><img src="compare/ref_screenshots/Housepets.png" width="200" alt="Housepets"></a><br><sub><b>Housepets</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Hurricane.png"><img src="compare/ref_screenshots/Hurricane.png" width="200" alt="Hurricane"></a><br><sub><b>Hurricane</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Insomnia_v2.png"><img src="compare/ref_screenshots/Insomnia_v2.png" width="200" alt="Insomnia_v2"></a><br><sub><b>Insomnia_v2</b></sub><br><sub><em>rockbox-2014.10@desktopwarrior</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Inspiration2K11.png"><img src="compare/ref_screenshots/Inspiration2K11.png" width="200" alt="Inspiration2K11"></a><br><sub><b>Inspiration2K11</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Interstellar.png"><img src="compare/ref_screenshots/Interstellar.png" width="200" alt="Interstellar"></a><br><sub><b>Interstellar</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Ironcrad.png"><img src="compare/ref_screenshots/Ironcrad.png" width="200" alt="Ironcrad"></a><br><sub><b>Ironcrad</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Jive.png"><img src="compare/ref_screenshots/Jive.png" width="200" alt="Jive"></a><br><sub><b>Jive</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Jive_mono.png"><img src="compare/ref_screenshots/Jive_mono.png" width="200" alt="Jive_mono"></a><br><sub><b>Jive_mono</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/KnightboxD3.png"><img src="compare/ref_screenshots/KnightboxD3.png" width="200" alt="KnightboxD3"></a><br><sub><b>KnightboxD3</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/KratoJetVP.png"><img src="compare/ref_screenshots/KratoJetVP.png" width="200" alt="KratoJetVP"></a><br><sub><b>KratoJetVP</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/wps_screenshots/Lavenia2.png"><img src="compare/wps_screenshots/Lavenia2.png" width="200" alt="Lavenia2"></a><br><sub><b>Lavenia2</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/LeBoillium.png"><img src="compare/ref_screenshots/LeBoillium.png" width="200" alt="LeBoillium"></a><br><sub><b>LeBoillium</b></sub><br><sub><em>Nicolas Boillot with Ludovic J</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Less.png"><img src="compare/ref_screenshots/Less.png" width="200" alt="Less"></a><br><sub><b>Less</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/LightRays.png"><img src="compare/ref_screenshots/LightRays.png" width="200" alt="LightRays"></a><br><sub><b>LightRays</b></sub><br><sub><em>jacobllavoie@gmail.com</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Lightning.png"><img src="compare/ref_screenshots/Lightning.png" width="200" alt="Lightning"></a><br><sub><b>Lightning</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/LookAtMe.png"><img src="compare/ref_screenshots/LookAtMe.png" width="200" alt="LookAtMe"></a><br><sub><b>LookAtMe</b></sub></td>
  <td align="center"><a href="compare/wps_screenshots/LowerThirds.v2.png"><img src="compare/wps_screenshots/LowerThirds.v2.png" width="200" alt="LowerThirds.v2"></a><br><sub><b>LowerThirds.v2</b></sub><br><sub><em>Norbert Kurzel</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/MStyle.png"><img src="compare/ref_screenshots/MStyle.png" width="200" alt="MStyle"></a><br><sub><b>MStyle</b></sub><br><sub><em>Malte Eggers</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Magnolia.png"><img src="compare/ref_screenshots/Magnolia.png" width="200" alt="Magnolia"></a><br><sub><b>Magnolia</b></sub><br><sub><em>P Poorten</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/MetalBoxAmp.png"><img src="compare/ref_screenshots/MetalBoxAmp.png" width="200" alt="MetalBoxAmp"></a><br><sub><b>MetalBoxAmp</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/MetalGear.png"><img src="compare/ref_screenshots/MetalGear.png" width="200" alt="MetalGear"></a><br><sub><b>MetalGear</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/MinimalX.png"><img src="compare/ref_screenshots/MinimalX.png" width="200" alt="MinimalX"></a><br><sub><b>MinimalX</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/MinimalY.png"><img src="compare/ref_screenshots/MinimalY.png" width="200" alt="MinimalY"></a><br><sub><b>MinimalY</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/ModernBox.png"><img src="compare/ref_screenshots/ModernBox.png" width="200" alt="ModernBox"></a><br><sub><b>ModernBox</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Molten Cobalt.png"><img src="compare/ref_screenshots/Molten Cobalt.png" width="200" alt="Molten Cobalt"></a><br><sub><b>Molten Cobalt</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Narush.png"><img src="compare/ref_screenshots/Narush.png" width="200" alt="Narush"></a><br><sub><b>Narush</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Nether.png"><img src="compare/ref_screenshots/Nether.png" width="200" alt="Nether"></a><br><sub><b>Nether</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Neu.png"><img src="compare/ref_screenshots/Neu.png" width="200" alt="Neu"></a><br><sub><b>Neu</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Nexus.png"><img src="compare/ref_screenshots/Nexus.png" width="200" alt="Nexus"></a><br><sub><b>Nexus</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Nightpod.png"><img src="compare/ref_screenshots/Nightpod.png" width="200" alt="Nightpod"></a><br><sub><b>Nightpod</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Nuevo.Terminal.png"><img src="compare/ref_screenshots/Nuevo.Terminal.png" width="200" alt="Nuevo.Terminal"></a><br><sub><b>Nuevo.Terminal</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/OMNIBIT-X.png"><img src="compare/ref_screenshots/OMNIBIT-X.png" width="200" alt="OMNIBIT-X"></a><br><sub><b>OMNIBIT-X</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/ONI.png"><img src="compare/ref_screenshots/ONI.png" width="200" alt="ONI"></a><br><sub><b>ONI</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/OP_1.png"><img src="compare/ref_screenshots/OP_1.png" width="200" alt="OP_1"></a><br><sub><b>OP_1</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/OSSA.png"><img src="compare/ref_screenshots/OSSA.png" width="200" alt="OSSA"></a><br><sub><b>OSSA</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/OptimalInfo.png"><img src="compare/ref_screenshots/OptimalInfo.png" width="200" alt="OptimalInfo"></a><br><sub><b>OptimalInfo</b></sub><br><sub><em>Daniel Weck</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Orbit.png"><img src="compare/ref_screenshots/Orbit.png" width="200" alt="Orbit"></a><br><sub><b>Orbit</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Origami.png"><img src="compare/ref_screenshots/Origami.png" width="200" alt="Origami"></a><br><sub><b>Origami</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/wps_screenshots/PUTC.png"><img src="compare/wps_screenshots/PUTC.png" width="200" alt="PUTC"></a><br><sub><b>PUTC</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Pen&Paper_plus.png"><img src="compare/ref_screenshots/Pen&Paper_plus.png" width="200" alt="Pen&Paper_plus"></a><br><sub><b>Pen&Paper_plus</b></sub><br><sub><em>Humberto Santana</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Pictures.png"><img src="compare/ref_screenshots/Pictures.png" width="200" alt="Pictures"></a><br><sub><b>Pictures</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Plain&Simple.png"><img src="compare/ref_screenshots/Plain&Simple.png" width="200" alt="Plain&Simple"></a><br><sub><b>Plain&Simple</b></sub><br><sub><em>Philip Mourdjis</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Planet.png"><img src="compare/ref_screenshots/Planet.png" width="200" alt="Planet"></a><br><sub><b>Planet</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Plastic.png"><img src="compare/ref_screenshots/Plastic.png" width="200" alt="Plastic"></a><br><sub><b>Plastic</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/PodBlue.png"><img src="compare/ref_screenshots/PodBlue.png" width="200" alt="PodBlue"></a><br><sub><b>PodBlue</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/PodOne.png"><img src="compare/ref_screenshots/PodOne.png" width="200" alt="PodOne"></a><br><sub><b>PodOne</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/PodTwo.png"><img src="compare/ref_screenshots/PodTwo.png" width="200" alt="PodTwo"></a><br><sub><b>PodTwo</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/PodcastInfo.png"><img src="compare/ref_screenshots/PodcastInfo.png" width="200" alt="PodcastInfo"></a><br><sub><b>PodcastInfo</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Pro.png"><img src="compare/ref_screenshots/Pro.png" width="200" alt="Pro"></a><br><sub><b>Pro</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Pulse50.png"><img src="compare/ref_screenshots/Pulse50.png" width="200" alt="Pulse50"></a><br><sub><b>Pulse50</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/RED.png"><img src="compare/ref_screenshots/RED.png" width="200" alt="RED"></a><br><sub><b>RED</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/RatPod.png"><img src="compare/ref_screenshots/RatPod.png" width="200" alt="RatPod"></a><br><sub><b>RatPod</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/ReBalanced.png"><img src="compare/ref_screenshots/ReBalanced.png" width="200" alt="ReBalanced"></a><br><sub><b>ReBalanced</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/RedBox.png"><img src="compare/ref_screenshots/RedBox.png" width="200" alt="RedBox"></a><br><sub><b>RedBox</b></sub><br><sub><em>Michal Santavy</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Redline320.png"><img src="compare/ref_screenshots/Redline320.png" width="200" alt="Redline320"></a><br><sub><b>Redline320</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Redt.png"><img src="compare/ref_screenshots/Redt.png" width="200" alt="Redt"></a><br><sub><b>Redt</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Road.png"><img src="compare/ref_screenshots/Road.png" width="200" alt="Road"></a><br><sub><b>Road</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/RockFlow.png"><img src="compare/ref_screenshots/RockFlow.png" width="200" alt="RockFlow"></a><br><sub><b>RockFlow</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Rock_Beats.png"><img src="compare/ref_screenshots/Rock_Beats.png" width="200" alt="Rock_Beats"></a><br><sub><b>Rock_Beats</b></sub><br><sub><em>Alex Mayer</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Rocker_Alt.png"><img src="compare/ref_screenshots/Rocker_Alt.png" width="200" alt="Rocker_Alt"></a><br><sub><b>Rocker_Alt</b></sub></td>
  <td align="center"><a href="compare/wps_screenshots/SIMPLE-D2P.png"><img src="compare/wps_screenshots/SIMPLE-D2P.png" width="200" alt="SIMPLE-D2P"></a><br><sub><b>SIMPLE-D2P</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/SKIDMARK.png"><img src="compare/ref_screenshots/SKIDMARK.png" width="200" alt="SKIDMARK"></a><br><sub><b>SKIDMARK</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Satellite.png"><img src="compare/ref_screenshots/Satellite.png" width="200" alt="Satellite"></a><br><sub><b>Satellite</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/SeaSky.png"><img src="compare/ref_screenshots/SeaSky.png" width="200" alt="SeaSky"></a><br><sub><b>SeaSky</b></sub></td>
  <td align="center"><a href="compare/wps_screenshots/SentinelAA.png"><img src="compare/wps_screenshots/SentinelAA.png" width="200" alt="SentinelAA"></a><br><sub><b>SentinelAA</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/ShadesOfBlack.png"><img src="compare/ref_screenshots/ShadesOfBlack.png" width="200" alt="ShadesOfBlack"></a><br><sub><b>ShadesOfBlack</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/ShadowNova.png"><img src="compare/ref_screenshots/ShadowNova.png" width="200" alt="ShadowNova"></a><br><sub><b>ShadowNova</b></sub><br><sub><em>Scott Richards</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Simple_Blue.png"><img src="compare/ref_screenshots/Simple_Blue.png" width="200" alt="Simple_Blue"></a><br><sub><b>Simple_Blue</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Sky.png"><img src="compare/ref_screenshots/Sky.png" width="200" alt="Sky"></a><br><sub><b>Sky</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Snappy.png"><img src="compare/ref_screenshots/Snappy.png" width="200" alt="Snappy"></a><br><sub><b>Snappy</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/SpartanBlack.png"><img src="compare/ref_screenshots/SpartanBlack.png" width="200" alt="SpartanBlack"></a><br><sub><b>SpartanBlack</b></sub><br><sub><em>Humberto Santana</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Spectrum320.png"><img src="compare/ref_screenshots/Spectrum320.png" width="200" alt="Spectrum320"></a><br><sub><b>Spectrum320</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Starfield.png"><img src="compare/ref_screenshots/Starfield.png" width="200" alt="Starfield"></a><br><sub><b>Starfield</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Sudan.png"><img src="compare/ref_screenshots/Sudan.png" width="200" alt="Sudan"></a><br><sub><b>Sudan</b></sub><br><sub><em>Johan Swetzén jswetzen@gmail.c</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Symmetry.png"><img src="compare/ref_screenshots/Symmetry.png" width="200" alt="Symmetry"></a><br><sub><b>Symmetry</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Tenebre.png"><img src="compare/ref_screenshots/Tenebre.png" width="200" alt="Tenebre"></a><br><sub><b>Tenebre</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/TerminalTwo.png"><img src="compare/ref_screenshots/TerminalTwo.png" width="200" alt="TerminalTwo"></a><br><sub><b>TerminalTwo</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/TheDevice.png"><img src="compare/ref_screenshots/TheDevice.png" width="200" alt="TheDevice"></a><br><sub><b>TheDevice</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Theme X-AA.png"><img src="compare/ref_screenshots/Theme X-AA.png" width="200" alt="Theme X-AA"></a><br><sub><b>Theme X-AA</b></sub><br><sub><em>Album Art mod: ryan2632	origin</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/ThemeThree.png"><img src="compare/ref_screenshots/ThemeThree.png" width="200" alt="ThemeThree"></a><br><sub><b>ThemeThree</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Themify_2.png"><img src="compare/ref_screenshots/Themify_2.png" width="200" alt="Themify_2"></a><br><sub><b>Themify_2</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/ThinBasic.png"><img src="compare/ref_screenshots/ThinBasic.png" width="200" alt="ThinBasic"></a><br><sub><b>ThinBasic</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Tubes.png"><img src="compare/ref_screenshots/Tubes.png" width="200" alt="Tubes"></a><br><sub><b>Tubes</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Ultima.png"><img src="compare/ref_screenshots/Ultima.png" width="200" alt="Ultima"></a><br><sub><b>Ultima</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/UniCatcher.png"><img src="compare/ref_screenshots/UniCatcher.png" width="200" alt="UniCatcher"></a><br><sub><b>UniCatcher</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Vaders.png"><img src="compare/ref_screenshots/Vaders.png" width="200" alt="Vaders"></a><br><sub><b>Vaders</b></sub><br><sub><em>P Poorten</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/VerginaSun.png"><img src="compare/ref_screenshots/VerginaSun.png" width="200" alt="VerginaSun"></a><br><sub><b>VerginaSun</b></sub><br><sub><em>Richard Nease</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/WhiteAndGrey.png"><img src="compare/ref_screenshots/WhiteAndGrey.png" width="200" alt="WhiteAndGrey"></a><br><sub><b>WhiteAndGrey</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Winterdark.png"><img src="compare/ref_screenshots/Winterdark.png" width="200" alt="Winterdark"></a><br><sub><b>Winterdark</b></sub><br><sub><em>Ross Thompson</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Wisp.png"><img src="compare/ref_screenshots/Wisp.png" width="200" alt="Wisp"></a><br><sub><b>Wisp</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Woods.png"><img src="compare/ref_screenshots/Woods.png" width="200" alt="Woods"></a><br><sub><b>Woods</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/XP.png"><img src="compare/ref_screenshots/XP.png" width="200" alt="XP"></a><br><sub><b>XP</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/YourChoice.png"><img src="compare/ref_screenshots/YourChoice.png" width="200" alt="YourChoice"></a><br><sub><b>YourChoice</b></sub><br><sub><em>MacBack</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/aberrockv2.png"><img src="compare/ref_screenshots/aberrockv2.png" width="200" alt="aberrockv2"></a><br><sub><b>aberrockv2</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/amabee.png"><img src="compare/ref_screenshots/amabee.png" width="200" alt="amabee"></a><br><sub><b>amabee</b></sub><br><sub><em>CrOcO</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/amusicpodds.png"><img src="compare/ref_screenshots/amusicpodds.png" width="200" alt="amusicpodds"></a><br><sub><b>amusicpodds</b></sub><br><sub><em>David Barkan</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/arboxWidgets.png"><img src="compare/ref_screenshots/arboxWidgets.png" width="200" alt="arboxWidgets"></a><br><sub><b>arboxWidgets</b></sub><br><sub><em>Humberto Santana</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/arc-en-ciel.png"><img src="compare/ref_screenshots/arc-en-ciel.png" width="200" alt="arc-en-ciel"></a><br><sub><b>arc-en-ciel</b></sub><br><sub><em>Simon Rothen</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/aroundthelake.png"><img src="compare/ref_screenshots/aroundthelake.png" width="200" alt="aroundthelake"></a><br><sub><b>aroundthelake</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/arrows.png"><img src="compare/ref_screenshots/arrows.png" width="200" alt="arrows"></a><br><sub><b>arrows</b></sub><br><sub><em>david_randler@web.de</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/arrowsBlue.png"><img src="compare/ref_screenshots/arrowsBlue.png" width="200" alt="arrowsBlue"></a><br><sub><b>arrowsBlue</b></sub><br><sub><em>david_randler@web.de</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/beebox.png"><img src="compare/ref_screenshots/beebox.png" width="200" alt="beebox"></a><br><sub><b>beebox</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/bill-2019.png"><img src="compare/ref_screenshots/bill-2019.png" width="200" alt="bill-2019"></a><br><sub><b>bill-2019</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/bill-2020.png"><img src="compare/ref_screenshots/bill-2020.png" width="200" alt="bill-2020"></a><br><sub><b>bill-2020</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/bloodbox.png"><img src="compare/ref_screenshots/bloodbox.png" width="200" alt="bloodbox"></a><br><sub><b>bloodbox</b></sub><br><sub><em>Poodlemastah</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/blue-mood.png"><img src="compare/ref_screenshots/blue-mood.png" width="200" alt="blue-mood"></a><br><sub><b>blue-mood</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/blue_sea.png"><img src="compare/ref_screenshots/blue_sea.png" width="200" alt="blue_sea"></a><br><sub><b>blue_sea</b></sub><br><sub><em>P Poorten</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/bluesands.png"><img src="compare/ref_screenshots/bluesands.png" width="200" alt="bluesands"></a><br><sub><b>bluesands</b></sub></td>
  <td align="center"><a href="compare/wps_screenshots/boeselhack_v320.png"><img src="compare/wps_screenshots/boeselhack_v320.png" width="200" alt="boeselhack_v320"></a><br><sub><b>boeselhack_v320</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/boofers.png"><img src="compare/ref_screenshots/boofers.png" width="200" alt="boofers"></a><br><sub><b>boofers</b></sub><br><sub><em>Vitaliy Sharykin</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/boombox.png"><img src="compare/ref_screenshots/boombox.png" width="200" alt="boombox"></a><br><sub><b>boombox</b></sub><br><sub><em>Sockbox</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/boombox2.png"><img src="compare/ref_screenshots/boombox2.png" width="200" alt="boombox2"></a><br><sub><b>boombox2</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/boxes.png"><img src="compare/ref_screenshots/boxes.png" width="200" alt="boxes"></a><br><sub><b>boxes</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/boxes2.png"><img src="compare/ref_screenshots/boxes2.png" width="200" alt="boxes2"></a><br><sub><b>boxes2</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/breeze.png"><img src="compare/ref_screenshots/breeze.png" width="200" alt="breeze"></a><br><sub><b>breeze</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/brushedmetal.png"><img src="compare/ref_screenshots/brushedmetal.png" width="200" alt="brushedmetal"></a><br><sub><b>brushedmetal</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/brushedmetal_alt.png"><img src="compare/ref_screenshots/brushedmetal_alt.png" width="200" alt="brushedmetal_alt"></a><br><sub><b>brushedmetal_alt</b></sub><br><sub><em>Corey - blackthunder42</em></sub></td>
  <td align="center"><a href="compare/wps_screenshots/cBrownPlastic_aware.png"><img src="compare/wps_screenshots/cBrownPlastic_aware.png" width="200" alt="cBrownPlastic_aware"></a><br><sub><b>cBrownPlastic_aware</b></sub><br><sub><em>Carl Slomowitz</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/citrate.png"><img src="compare/ref_screenshots/citrate.png" width="200" alt="citrate"></a><br><sub><b>citrate</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/contrast.png"><img src="compare/ref_screenshots/contrast.png" width="200" alt="contrast"></a><br><sub><b>contrast</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/cread.png"><img src="compare/ref_screenshots/cread.png" width="200" alt="cread"></a><br><sub><b>cread</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/cyan.png"><img src="compare/ref_screenshots/cyan.png" width="200" alt="cyan"></a><br><sub><b>cyan</b></sub><br><sub><em>me@tcrass.de</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/deep_sea.png"><img src="compare/ref_screenshots/deep_sea.png" width="200" alt="deep_sea"></a><br><sub><b>deep_sea</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/desertsands.png"><img src="compare/ref_screenshots/desertsands.png" width="200" alt="desertsands"></a><br><sub><b>desertsands</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/die-bahn.png"><img src="compare/ref_screenshots/die-bahn.png" width="200" alt="die-bahn"></a><br><sub><b>die-bahn</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/droidmaterial_brown.png"><img src="compare/ref_screenshots/droidmaterial_brown.png" width="200" alt="droidmaterial_brown"></a><br><sub><b>droidmaterial_brown</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/wps_screenshots/e200_Steel_2.0.png"><img src="compare/wps_screenshots/e200_Steel_2.0.png" width="200" alt="e200_Steel_2.0"></a><br><sub><b>e200_Steel_2.0</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/electricbarsofcolour.png"><img src="compare/ref_screenshots/electricbarsofcolour.png" width="200" alt="electricbarsofcolour"></a><br><sub><b>electricbarsofcolour</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/failsafe-extended.png"><img src="compare/ref_screenshots/failsafe-extended.png" width="200" alt="failsafe-extended"></a><br><sub><b>failsafe-extended</b></sub><br><sub><em>Tim4c</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/film.png"><img src="compare/ref_screenshots/film.png" width="200" alt="film"></a><br><sub><b>film</b></sub><br><sub><em>Rob Schmersel</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/flames.png"><img src="compare/ref_screenshots/flames.png" width="200" alt="flames"></a><br><sub><b>flames</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/goldSpark.png"><img src="compare/ref_screenshots/goldSpark.png" width="200" alt="goldSpark"></a><br><sub><b>goldSpark</b></sub><br><sub><em>Marc Douglas Bookmeyer</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/green.png"><img src="compare/ref_screenshots/green.png" width="200" alt="green"></a><br><sub><b>green</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/green_circuit.png"><img src="compare/ref_screenshots/green_circuit.png" width="200" alt="green_circuit"></a><br><sub><b>green_circuit</b></sub><br><sub><em>P Poorten</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/haZZard.png"><img src="compare/ref_screenshots/haZZard.png" width="200" alt="haZZard"></a><br><sub><b>haZZard</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/haZZard2020.png"><img src="compare/ref_screenshots/haZZard2020.png" width="200" alt="haZZard2020"></a><br><sub><b>haZZard2020</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/hololike.png"><img src="compare/ref_screenshots/hololike.png" width="200" alt="hololike"></a><br><sub><b>hololike</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/iCatcher.png"><img src="compare/ref_screenshots/iCatcher.png" width="200" alt="iCatcher"></a><br><sub><b>iCatcher</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/iClean.png"><img src="compare/ref_screenshots/iClean.png" width="200" alt="iClean"></a><br><sub><b>iClean</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/iDark.png"><img src="compare/ref_screenshots/iDark.png" width="200" alt="iDark"></a><br><sub><b>iDark</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/iPhosha-v1.1.png"><img src="compare/ref_screenshots/iPhosha-v1.1.png" width="200" alt="iPhosha-v1.1"></a><br><sub><b>iPhosha-v1.1</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/iPodOS.png"><img src="compare/ref_screenshots/iPodOS.png" width="200" alt="iPodOS"></a><br><sub><b>iPodOS</b></sub><br><sub><em>churbum</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/iPodUbuntu.png"><img src="compare/ref_screenshots/iPodUbuntu.png" width="200" alt="iPodUbuntu"></a><br><sub><b>iPodUbuntu</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/iRetro.png"><img src="compare/ref_screenshots/iRetro.png" width="200" alt="iRetro"></a><br><sub><b>iRetro</b></sub><br><sub><em>millim</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/icsstyle.png"><img src="compare/ref_screenshots/icsstyle.png" width="200" alt="icsstyle"></a><br><sub><b>icsstyle</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/ipodWidgets.png"><img src="compare/ref_screenshots/ipodWidgets.png" width="200" alt="ipodWidgets"></a><br><sub><b>ipodWidgets</b></sub><br><sub><em>Keith Perri</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/jack_albumart.png"><img src="compare/ref_screenshots/jack_albumart.png" width="200" alt="jack_albumart"></a><br><sub><b>jack_albumart</b></sub></td>
  <td align="center"><a href="compare/wps_screenshots/jedi.png"><img src="compare/wps_screenshots/jedi.png" width="200" alt="jedi"></a><br><sub><b>jedi</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/kullah-fool.png"><img src="compare/ref_screenshots/kullah-fool.png" width="200" alt="kullah-fool"></a><br><sub><b>kullah-fool</b></sub><br><sub><em>G. Dicky Cheezums III</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/lebellium_Samsung-like.png"><img src="compare/ref_screenshots/lebellium_Samsung-like.png" width="200" alt="lebellium_Samsung-like"></a><br><sub><b>lebellium_Samsung-like</b></sub><br><sub><em>Ludovic Jakimon</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/wps_screenshots/light_and_simple.png"><img src="compare/wps_screenshots/light_and_simple.png" width="200" alt="light_and_simple"></a><br><sub><b>light_and_simple</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/macLike.png"><img src="compare/ref_screenshots/macLike.png" width="200" alt="macLike"></a><br><sub><b>macLike</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/material.png"><img src="compare/ref_screenshots/material.png" width="200" alt="material"></a><br><sub><b>material</b></sub><br><sub><em>Roman Levkin</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/medieval.png"><img src="compare/ref_screenshots/medieval.png" width="200" alt="medieval"></a><br><sub><b>medieval</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/mind.png"><img src="compare/ref_screenshots/mind.png" width="200" alt="mind"></a><br><sub><b>mind</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/minimal_RTCsync.png"><img src="compare/ref_screenshots/minimal_RTCsync.png" width="200" alt="minimal_RTCsync"></a><br><sub><b>minimal_RTCsync</b></sub><br><sub><em>Monica G.</em></sub></td>
  <td align="center"><a href="compare/wps_screenshots/minimal_retro.png"><img src="compare/wps_screenshots/minimal_retro.png" width="200" alt="minimal_retro"></a><br><sub><b>minimal_retro</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/muchinfo.png"><img src="compare/ref_screenshots/muchinfo.png" width="200" alt="muchinfo"></a><br><sub><b>muchinfo</b></sub><br><sub><em>oid_maps |aT[ airpost net</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/wps_screenshots/mysansa.png"><img src="compare/wps_screenshots/mysansa.png" width="200" alt="mysansa"></a><br><sub><b>mysansa</b></sub><br><sub><em>wex@supertel.fi</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/nClix.png"><img src="compare/ref_screenshots/nClix.png" width="200" alt="nClix"></a><br><sub><b>nClix</b></sub><br><sub><em>Billy Blair</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/nerdSketch.png"><img src="compare/ref_screenshots/nerdSketch.png" width="200" alt="nerdSketch"></a><br><sub><b>nerdSketch</b></sub><br><sub><em>Humberto Santana</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/notgray.png"><img src="compare/ref_screenshots/notgray.png" width="200" alt="notgray"></a><br><sub><b>notgray</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/peakcolour.png"><img src="compare/ref_screenshots/peakcolour.png" width="200" alt="peakcolour"></a><br><sub><b>peakcolour</b></sub><br><sub><em>Bobby van Dam aka diabloNL</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/pink_petal.png"><img src="compare/ref_screenshots/pink_petal.png" width="200" alt="pink_petal"></a><br><sub><b>pink_petal</b></sub><br><sub><em>P Poorten</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/pixelsky.png"><img src="compare/ref_screenshots/pixelsky.png" width="200" alt="pixelsky"></a><br><sub><b>pixelsky</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/plans.png"><img src="compare/ref_screenshots/plans.png" width="200" alt="plans"></a><br><sub><b>plans</b></sub><br><sub><em>kevin plattner</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/prepod.png"><img src="compare/ref_screenshots/prepod.png" width="200" alt="prepod"></a><br><sub><b>prepod</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/rayboradio_OB.png"><img src="compare/ref_screenshots/rayboradio_OB.png" width="200" alt="rayboradio_OB"></a><br><sub><b>rayboradio_OB</b></sub><br><sub><em>Humberto Santana</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/red_leaves.png"><img src="compare/ref_screenshots/red_leaves.png" width="200" alt="red_leaves"></a><br><sub><b>red_leaves</b></sub><br><sub><em>P Poorten</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/rockblack.png"><img src="compare/ref_screenshots/rockblack.png" width="200" alt="rockblack"></a><br><sub><b>rockblack</b></sub><br><sub><em>: k3ttc4r :: http://kettcar.py</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/wps_screenshots/rockbox_d3.png"><img src="compare/wps_screenshots/rockbox_d3.png" width="200" alt="rockbox_d3"></a><br><sub><b>rockbox_d3</b></sub></td>
  <td align="center"><a href="compare/wps_screenshots/rockbox_d3G.png"><img src="compare/wps_screenshots/rockbox_d3G.png" width="200" alt="rockbox_d3G"></a><br><sub><b>rockbox_d3G</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/rockit-lb.png"><img src="compare/ref_screenshots/rockit-lb.png" width="200" alt="rockit-lb"></a><br><sub><b>rockit-lb</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/rust.png"><img src="compare/ref_screenshots/rust.png" width="200" alt="rust"></a><br><sub><b>rust</b></sub><br><sub><em>gary_light14@yahoo.ca</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/scenicpod.png"><img src="compare/ref_screenshots/scenicpod.png" width="200" alt="scenicpod"></a><br><sub><b>scenicpod</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/seek_n_destroy_modified.png"><img src="compare/ref_screenshots/seek_n_destroy_modified.png" width="200" alt="seek_n_destroy_modified"></a><br><sub><b>seek_n_destroy_modified</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/simplex.png"><img src="compare/ref_screenshots/simplex.png" width="200" alt="simplex"></a><br><sub><b>simplex</b></sub><br><sub><em>Gary Light</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/simply_green.png"><img src="compare/ref_screenshots/simply_green.png" width="200" alt="simply_green"></a><br><sub><b>simply_green</b></sub><br><sub><em>Brandon Barrington</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/slant.png"><img src="compare/ref_screenshots/slant.png" width="200" alt="slant"></a><br><sub><b>slant</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/slick_bushfire.png"><img src="compare/ref_screenshots/slick_bushfire.png" width="200" alt="slick_bushfire"></a><br><sub><b>slick_bushfire</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/slick_letitblue.png"><img src="compare/ref_screenshots/slick_letitblue.png" width="200" alt="slick_letitblue"></a><br><sub><b>slick_letitblue</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/snespod.png"><img src="compare/ref_screenshots/snespod.png" width="200" alt="snespod"></a><br><sub><b>snespod</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/softblue.png"><img src="compare/ref_screenshots/softblue.png" width="200" alt="softblue"></a><br><sub><b>softblue</b></sub><br><sub><em>adriano.lols@gmail.com</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/sport_x3.png"><img src="compare/ref_screenshots/sport_x3.png" width="200" alt="sport_x3"></a><br><sub><b>sport_x3</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/styleblue.png"><img src="compare/ref_screenshots/styleblue.png" width="200" alt="styleblue"></a><br><sub><b>styleblue</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/tapedeck.png"><img src="compare/ref_screenshots/tapedeck.png" width="200" alt="tapedeck"></a><br><sub><b>tapedeck</b></sub><br><sub><em>Krzysztof Czarnecki - krzycho.</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/terminal.png"><img src="compare/ref_screenshots/terminal.png" width="200" alt="terminal"></a><br><sub><b>terminal</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/themify.png"><img src="compare/ref_screenshots/themify.png" width="200" alt="themify"></a><br><sub><b>themify</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/tokyo_subway.png"><img src="compare/ref_screenshots/tokyo_subway.png" width="200" alt="tokyo_subway"></a><br><sub><b>tokyo_subway</b></sub><br><sub><em>Bastien "Grungi Ankhfire" Gori</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/water-paper.png"><img src="compare/ref_screenshots/water-paper.png" width="200" alt="water-paper"></a><br><sub><b>water-paper</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/wavy.png"><img src="compare/ref_screenshots/wavy.png" width="200" alt="wavy"></a><br><sub><b>wavy</b></sub></td>
  <td align="center"><a href="compare/wps_screenshots/white ice 2.png"><img src="compare/wps_screenshots/white ice 2.png" width="200" alt="white ice 2"></a><br><sub><b>white ice 2</b></sub><br><sub><em>lukslince@hotmail.com</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/whiteyv2.png"><img src="compare/ref_screenshots/whiteyv2.png" width="200" alt="whiteyv2"></a><br><sub><b>whiteyv2</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/wmp11.png"><img src="compare/ref_screenshots/wmp11.png" width="200" alt="wmp11"></a><br><sub><b>wmp11</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/x8-2.png"><img src="compare/ref_screenshots/x8-2.png" width="200" alt="x8-2"></a><br><sub><b>x8-2</b></sub><br><sub><em>SockBox & P Poorten</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/xhibition.png"><img src="compare/ref_screenshots/xhibition.png" width="200" alt="xhibition"></a><br><sub><b>xhibition</b></sub><br><sub><em>Justin Fite - jdotfite@gmail.c</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/xplorr.png"><img src="compare/ref_screenshots/xplorr.png" width="200" alt="xplorr"></a><br><sub><b>xplorr</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/yellow_maple.png"><img src="compare/ref_screenshots/yellow_maple.png" width="200" alt="yellow_maple"></a><br><sub><b>yellow_maple</b></sub><br><sub><em>P Poorten</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/yellow_rose.png"><img src="compare/ref_screenshots/yellow_rose.png" width="200" alt="yellow_rose"></a><br><sub><b>yellow_rose</b></sub><br><sub><em>P Poorten</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/zezayer.png"><img src="compare/ref_screenshots/zezayer.png" width="200" alt="zezayer"></a><br><sub><b>zezayer</b></sub></td>
  <td></td>
  <td></td>
</tr>
</table>

---

## ✅ Safe Themes

These **472 themes** passed visual review — correct layout, colours, and no rendering artefacts on the Shanling Y1.

<table>
<tr>
  <td align="center"><a href="compare/ref_screenshots/1ST_GEN_REMIX.png"><img src="compare/ref_screenshots/1ST_GEN_REMIX.png" width="200" alt="1ST_GEN_REMIX"></a><br><sub><b>1ST_GEN_REMIX</b></sub><br><sub><em>Monica G.</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/AAAudio.png"><img src="compare/ref_screenshots/AAAudio.png" width="200" alt="AAAudio"></a><br><sub><b>AAAudio</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/AAFreak.png"><img src="compare/ref_screenshots/AAFreak.png" width="200" alt="AAFreak"></a><br><sub><b>AAFreak</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/AF_Flow.png"><img src="compare/ref_screenshots/AF_Flow.png" width="200" alt="AF_Flow"></a><br><sub><b>AF_Flow</b></sub><br><sub><em>AsusFreak</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/AF_Metal.png"><img src="compare/ref_screenshots/AF_Metal.png" width="200" alt="AF_Metal"></a><br><sub><b>AF_Metal</b></sub><br><sub><em>AsusFreak</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/AF_Squeeze.png"><img src="compare/ref_screenshots/AF_Squeeze.png" width="200" alt="AF_Squeeze"></a><br><sub><b>AF_Squeeze</b></sub><br><sub><em>AsusFreak</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/AF_iAudio7.png"><img src="compare/ref_screenshots/AF_iAudio7.png" width="200" alt="AF_iAudio7"></a><br><sub><b>AF_iAudio7</b></sub><br><sub><em>AsusFreak</em></sub></td>
  <td align="center"><a href="compare/wps_screenshots/AR-150-2.png"><img src="compare/wps_screenshots/AR-150-2.png" width="200" alt="AR-150-2"></a><br><sub><b>AR-150-2</b></sub><br><sub><em>Vasiliy Kucher</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/AW200.png"><img src="compare/ref_screenshots/AW200.png" width="200" alt="AW200"></a><br><sub><b>AW200</b></sub><br><sub><em>Humberto Santana</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/AW200glass.png"><img src="compare/ref_screenshots/AW200glass.png" width="200" alt="AW200glass"></a><br><sub><b>AW200glass</b></sub><br><sub><em>Humberto Santana</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Aero.png"><img src="compare/ref_screenshots/Aero.png" width="200" alt="Aero"></a><br><sub><b>Aero</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/AeroG.png"><img src="compare/ref_screenshots/AeroG.png" width="200" alt="AeroG"></a><br><sub><b>AeroG</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/AeroY.png"><img src="compare/ref_screenshots/AeroY.png" width="200" alt="AeroY"></a><br><sub><b>AeroY</b></sub></td>
  <td align="center"><a href="compare/wps_screenshots/AirTurquoise.png"><img src="compare/wps_screenshots/AirTurquoise.png" width="200" alt="AirTurquoise"></a><br><sub><b>AirTurquoise</b></sub><br><sub><em>Gabriel Rosenthal</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Ambigen.png"><img src="compare/ref_screenshots/Ambigen.png" width="200" alt="Ambigen"></a><br><sub><b>Ambigen</b></sub><br><sub><em>@geniscope http://pavonismon</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Apl_Inspirat.png"><img src="compare/ref_screenshots/Apl_Inspirat.png" width="200" alt="Apl_Inspirat"></a><br><sub><b>Apl_Inspirat</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Ash.png"><img src="compare/ref_screenshots/Ash.png" width="200" alt="Ash"></a><br><sub><b>Ash</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Ash2.png"><img src="compare/ref_screenshots/Ash2.png" width="200" alt="Ash2"></a><br><sub><b>Ash2</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Azure.png"><img src="compare/ref_screenshots/Azure.png" width="200" alt="Azure"></a><br><sub><b>Azure</b></sub><br><sub><em>Thanos Tsakiris</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/BACKBONE.png"><img src="compare/ref_screenshots/BACKBONE.png" width="200" alt="BACKBONE"></a><br><sub><b>BACKBONE</b></sub><br><sub><em>Monica G.</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/BACKBONE_CJK_V8.png"><img src="compare/ref_screenshots/BACKBONE_CJK_V8.png" width="200" alt="BACKBONE_CJK_V8"></a><br><sub><b>BACKBONE_CJK_V8</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Basta.png"><img src="compare/ref_screenshots/Basta.png" width="200" alt="Basta"></a><br><sub><b>Basta</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Beansprout.png"><img src="compare/ref_screenshots/Beansprout.png" width="200" alt="Beansprout"></a><br><sub><b>Beansprout</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Beaumont.png"><img src="compare/ref_screenshots/Beaumont.png" width="200" alt="Beaumont"></a><br><sub><b>Beaumont</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/BigInfoAA.png"><img src="compare/ref_screenshots/BigInfoAA.png" width="200" alt="BigInfoAA"></a><br><sub><b>BigInfoAA</b></sub></td>
  <td align="center"><a href="compare/wps_screenshots/Bill V1.png"><img src="compare/wps_screenshots/Bill V1.png" width="200" alt="Bill V1"></a><br><sub><b>Bill V1</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Black N Green.png"><img src="compare/ref_screenshots/Black N Green.png" width="200" alt="Black N Green"></a><br><sub><b>Black N Green</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Black N Red.png"><img src="compare/ref_screenshots/Black N Red.png" width="200" alt="Black N Red"></a><br><sub><b>Black N Red</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/BlackBoard.png"><img src="compare/ref_screenshots/BlackBoard.png" width="200" alt="BlackBoard"></a><br><sub><b>BlackBoard</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/BlackRoad.png"><img src="compare/ref_screenshots/BlackRoad.png" width="200" alt="BlackRoad"></a><br><sub><b>BlackRoad</b></sub><br><sub><em>countach@gmail.com</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/BlacknBlue_Glass2.png"><img src="compare/ref_screenshots/BlacknBlue_Glass2.png" width="200" alt="BlacknBlue_Glass2"></a><br><sub><b>BlacknBlue_Glass2</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/BlacknGreen_Glass2.png"><img src="compare/ref_screenshots/BlacknGreen_Glass2.png" width="200" alt="BlacknGreen_Glass2"></a><br><sub><b>BlacknGreen_Glass2</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Blue Quilt.png"><img src="compare/ref_screenshots/Blue Quilt.png" width="200" alt="Blue Quilt"></a><br><sub><b>Blue Quilt</b></sub><br><sub><em>Alex Vanderpol</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/BlueSteel.png"><img src="compare/ref_screenshots/BlueSteel.png" width="200" alt="BlueSteel"></a><br><sub><b>BlueSteel</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/BlueTheme.png"><img src="compare/ref_screenshots/BlueTheme.png" width="200" alt="BlueTheme"></a><br><sub><b>BlueTheme</b></sub><br><sub><em>P Poorten</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Bluet2.png"><img src="compare/ref_screenshots/Bluet2.png" width="200" alt="Bluet2"></a><br><sub><b>Bluet2</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Bookshelf.png"><img src="compare/ref_screenshots/Bookshelf.png" width="200" alt="Bookshelf"></a><br><sub><b>Bookshelf</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/BrushedGold.png"><img src="compare/ref_screenshots/BrushedGold.png" width="200" alt="BrushedGold"></a><br><sub><b>BrushedGold</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/CabbieClassic.png"><img src="compare/ref_screenshots/CabbieClassic.png" width="200" alt="CabbieClassic"></a><br><sub><b>CabbieClassic</b></sub></td>
  <td align="center"><a href="compare/wps_screenshots/CabbieV3mod.png"><img src="compare/wps_screenshots/CabbieV3mod.png" width="200" alt="CabbieV3mod"></a><br><sub><b>CabbieV3mod</b></sub><br><sub><em>Humberto Santana</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/CassettePod.png"><img src="compare/ref_screenshots/CassettePod.png" width="200" alt="CassettePod"></a><br><sub><b>CassettePod</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Christmas.png"><img src="compare/ref_screenshots/Christmas.png" width="200" alt="Christmas"></a><br><sub><b>Christmas</b></sub><br><sub><em>Johan Swetzén jswetzen@gmail</em></sub></td>
  <td align="center"><a href="compare/wps_screenshots/Classical_Dark.png"><img src="compare/wps_screenshots/Classical_Dark.png" width="200" alt="Classical_Dark"></a><br><sub><b>Classical_Dark</b></sub><br><sub><em>Heinrich Hiemesch</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Clean.png"><img src="compare/ref_screenshots/Clean.png" width="200" alt="Clean"></a><br><sub><b>Clean</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Colours4.png"><img src="compare/ref_screenshots/Colours4.png" width="200" alt="Colours4"></a><br><sub><b>Colours4</b></sub><br><sub><em>P Poorten</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Colours9.png"><img src="compare/ref_screenshots/Colours9.png" width="200" alt="Colours9"></a><br><sub><b>Colours9</b></sub><br><sub><em>P Poorten</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Contours.png"><img src="compare/ref_screenshots/Contours.png" width="200" alt="Contours"></a><br><sub><b>Contours</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Cover240.png"><img src="compare/ref_screenshots/Cover240.png" width="200" alt="Cover240"></a><br><sub><b>Cover240</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Crillum.png"><img src="compare/ref_screenshots/Crillum.png" width="200" alt="Crillum"></a><br><sub><b>Crillum</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/CrillumB.png"><img src="compare/ref_screenshots/CrillumB.png" width="200" alt="CrillumB"></a><br><sub><b>CrillumB</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Crisp.png"><img src="compare/ref_screenshots/Crisp.png" width="200" alt="Crisp"></a><br><sub><b>Crisp</b></sub><br><sub><em>jack yi</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Crunchy.png"><img src="compare/ref_screenshots/Crunchy.png" width="200" alt="Crunchy"></a><br><sub><b>Crunchy</b></sub><br><sub><em>Thomas Pfeifer</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Cuda [Blue].png"><img src="compare/ref_screenshots/Cuda [Blue].png" width="200" alt="Cuda [Blue]"></a><br><sub><b>Cuda [Blue]</b></sub><br><sub><em>michlinux@hotmail.com</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Cuda [Red].png"><img src="compare/ref_screenshots/Cuda [Red].png" width="200" alt="Cuda [Red]"></a><br><sub><b>Cuda [Red]</b></sub><br><sub><em>michlinux@hotmail.com</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/DAP-393.png"><img src="compare/ref_screenshots/DAP-393.png" width="200" alt="DAP-393"></a><br><sub><b>DAP-393</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/DGT anemone.png"><img src="compare/ref_screenshots/DGT anemone.png" width="200" alt="DGT anemone"></a><br><sub><b>DGT anemone</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/DGT bamboo.png"><img src="compare/ref_screenshots/DGT bamboo.png" width="200" alt="DGT bamboo"></a><br><sub><b>DGT bamboo</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/DGT blue anemone.png"><img src="compare/ref_screenshots/DGT blue anemone.png" width="200" alt="DGT blue anemone"></a><br><sub><b>DGT blue anemone</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/DGT curled leaf.png"><img src="compare/ref_screenshots/DGT curled leaf.png" width="200" alt="DGT curled leaf"></a><br><sub><b>DGT curled leaf</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/DGT deep.png"><img src="compare/ref_screenshots/DGT deep.png" width="200" alt="DGT deep"></a><br><sub><b>DGT deep</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/DGT desert.png"><img src="compare/ref_screenshots/DGT desert.png" width="200" alt="DGT desert"></a><br><sub><b>DGT desert</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/DGT forest.png"><img src="compare/ref_screenshots/DGT forest.png" width="200" alt="DGT forest"></a><br><sub><b>DGT forest</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/DGT infinity.png"><img src="compare/ref_screenshots/DGT infinity.png" width="200" alt="DGT infinity"></a><br><sub><b>DGT infinity</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/DGT oak.png"><img src="compare/ref_screenshots/DGT oak.png" width="200" alt="DGT oak"></a><br><sub><b>DGT oak</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/DGT pebble.png"><img src="compare/ref_screenshots/DGT pebble.png" width="200" alt="DGT pebble"></a><br><sub><b>DGT pebble</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/DGT red anemone.png"><img src="compare/ref_screenshots/DGT red anemone.png" width="200" alt="DGT red anemone"></a><br><sub><b>DGT red anemone</b></sub></td>
  <td align="center"><a href="compare/wps_screenshots/DGT red leaves.png"><img src="compare/wps_screenshots/DGT red leaves.png" width="200" alt="DGT red leaves"></a><br><sub><b>DGT red leaves</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/DGT soft coral.png"><img src="compare/ref_screenshots/DGT soft coral.png" width="200" alt="DGT soft coral"></a><br><sub><b>DGT soft coral</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/DancePuffDuo.png"><img src="compare/ref_screenshots/DancePuffDuo.png" width="200" alt="DancePuffDuo"></a><br><sub><b>DancePuffDuo</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Darkglass.png"><img src="compare/ref_screenshots/Darkglass.png" width="200" alt="Darkglass"></a><br><sub><b>Darkglass</b></sub></td>
  <td align="center"><a href="compare/wps_screenshots/DigiCurve - Alpha.png"><img src="compare/wps_screenshots/DigiCurve - Alpha.png" width="200" alt="DigiCurve - Alpha"></a><br><sub><b>DigiCurve - Alpha</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Digital.png"><img src="compare/ref_screenshots/Digital.png" width="200" alt="Digital"></a><br><sub><b>Digital</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Digital2.png"><img src="compare/ref_screenshots/Digital2.png" width="200" alt="Digital2"></a><br><sub><b>Digital2</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/DriveBox.png"><img src="compare/ref_screenshots/DriveBox.png" width="200" alt="DriveBox"></a><br><sub><b>DriveBox</b></sub><br><sub><em>countach@gmail.com</em></sub></td>
  <td align="center"><a href="compare/wps_screenshots/EightV1.1.png"><img src="compare/wps_screenshots/EightV1.1.png" width="200" alt="EightV1.1"></a><br><sub><b>EightV1.1</b></sub><br><sub><em>@geniscope http://pavonismon</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/EightV1.2A.png"><img src="compare/ref_screenshots/EightV1.2A.png" width="200" alt="EightV1.2A"></a><br><sub><b>EightV1.2A</b></sub><br><sub><em>@geniscope http://pavonismon</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/EightV1.2B.png"><img src="compare/ref_screenshots/EightV1.2B.png" width="200" alt="EightV1.2B"></a><br><sub><b>EightV1.2B</b></sub><br><sub><em>@geniscope http://pavonismon</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/EightV1.2C.png"><img src="compare/ref_screenshots/EightV1.2C.png" width="200" alt="EightV1.2C"></a><br><sub><b>EightV1.2C</b></sub><br><sub><em>@geniscope http://pavonismon</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/EightV1.2D.png"><img src="compare/ref_screenshots/EightV1.2D.png" width="200" alt="EightV1.2D"></a><br><sub><b>EightV1.2D</b></sub><br><sub><em>@geniscope http://pavonismon</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/EightV1.2E.png"><img src="compare/ref_screenshots/EightV1.2E.png" width="200" alt="EightV1.2E"></a><br><sub><b>EightV1.2E</b></sub><br><sub><em>@geniscope http://pavonismon</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Elem3.png"><img src="compare/ref_screenshots/Elem3.png" width="200" alt="Elem3"></a><br><sub><b>Elem3</b></sub><br><sub><em>Vicente Chung</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Epilogue.png"><img src="compare/ref_screenshots/Epilogue.png" width="200" alt="Epilogue"></a><br><sub><b>Epilogue</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/EpilogueRemix.png"><img src="compare/ref_screenshots/EpilogueRemix.png" width="200" alt="EpilogueRemix"></a><br><sub><b>EpilogueRemix</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/FP_2020C.png"><img src="compare/ref_screenshots/FP_2020C.png" width="200" alt="FP_2020C"></a><br><sub><b>FP_2020C</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/FP_Chicago.png"><img src="compare/ref_screenshots/FP_Chicago.png" width="200" alt="FP_Chicago"></a><br><sub><b>FP_Chicago</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/FP_GoldenLandscape.png"><img src="compare/ref_screenshots/FP_GoldenLandscape.png" width="200" alt="FP_GoldenLandscape"></a><br><sub><b>FP_GoldenLandscape</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/FP_London.png"><img src="compare/ref_screenshots/FP_London.png" width="200" alt="FP_London"></a><br><sub><b>FP_London</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/FP_London2.png"><img src="compare/ref_screenshots/FP_London2.png" width="200" alt="FP_London2"></a><br><sub><b>FP_London2</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/FP_Paris.png"><img src="compare/ref_screenshots/FP_Paris.png" width="200" alt="FP_Paris"></a><br><sub><b>FP_Paris</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/FP_Shanghai.png"><img src="compare/ref_screenshots/FP_Shanghai.png" width="200" alt="FP_Shanghai"></a><br><sub><b>FP_Shanghai</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/FP_Wave2.png"><img src="compare/ref_screenshots/FP_Wave2.png" width="200" alt="FP_Wave2"></a><br><sub><b>FP_Wave2</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/FarbeEin2.png"><img src="compare/ref_screenshots/FarbeEin2.png" width="200" alt="FarbeEin2"></a><br><sub><b>FarbeEin2</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/FleshAndBones.png"><img src="compare/ref_screenshots/FleshAndBones.png" width="200" alt="FleshAndBones"></a><br><sub><b>FleshAndBones</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Flow.png"><img src="compare/ref_screenshots/Flow.png" width="200" alt="Flow"></a><br><sub><b>Flow</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Flowb.png"><img src="compare/ref_screenshots/Flowb.png" width="200" alt="Flowb"></a><br><sub><b>Flowb</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Forest.png"><img src="compare/ref_screenshots/Forest.png" width="200" alt="Forest"></a><br><sub><b>Forest</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/FreshOS.png"><img src="compare/ref_screenshots/FreshOS.png" width="200" alt="FreshOS"></a><br><sub><b>FreshOS</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/FreshOS-Light.png"><img src="compare/ref_screenshots/FreshOS-Light.png" width="200" alt="FreshOS-Light"></a><br><sub><b>FreshOS-Light</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Friskys3B.png"><img src="compare/ref_screenshots/Friskys3B.png" width="200" alt="Friskys3B"></a><br><sub><b>Friskys3B</b></sub><br><sub><em>M. Loster</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/FullScreen.png"><img src="compare/ref_screenshots/FullScreen.png" width="200" alt="FullScreen"></a><br><sub><b>FullScreen</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/FullTouchD2.png"><img src="compare/ref_screenshots/FullTouchD2.png" width="200" alt="FullTouchD2"></a><br><sub><b>FullTouchD2</b></sub></td>
  <td align="center"><a href="compare/wps_screenshots/FuzeMod.png"><img src="compare/wps_screenshots/FuzeMod.png" width="200" alt="FuzeMod"></a><br><sub><b>FuzeMod</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/FuzeRock.png"><img src="compare/ref_screenshots/FuzeRock.png" width="200" alt="FuzeRock"></a><br><sub><b>FuzeRock</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/FuzeRock+.png"><img src="compare/ref_screenshots/FuzeRock+.png" width="200" alt="FuzeRock+"></a><br><sub><b>FuzeRock+</b></sub><br><sub><em>Terry Dale</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/GenericBlue.png"><img src="compare/ref_screenshots/GenericBlue.png" width="200" alt="GenericBlue"></a><br><sub><b>GenericBlue</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/GenericGreen.png"><img src="compare/ref_screenshots/GenericGreen.png" width="200" alt="GenericGreen"></a><br><sub><b>GenericGreen</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/GkTxT.png"><img src="compare/ref_screenshots/GkTxT.png" width="200" alt="GkTxT"></a><br><sub><b>GkTxT</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/GlassyCircuit.png"><img src="compare/ref_screenshots/GlassyCircuit.png" width="200" alt="GlassyCircuit"></a><br><sub><b>GlassyCircuit</b></sub><br><sub><em>P Poorten</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/GlassyMulti.png"><img src="compare/ref_screenshots/GlassyMulti.png" width="200" alt="GlassyMulti"></a><br><sub><b>GlassyMulti</b></sub><br><sub><em>P Poorten</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/GlassyPurple.png"><img src="compare/ref_screenshots/GlassyPurple.png" width="200" alt="GlassyPurple"></a><br><sub><b>GlassyPurple</b></sub><br><sub><em>P Poorten</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/GoldRush.png"><img src="compare/ref_screenshots/GoldRush.png" width="200" alt="GoldRush"></a><br><sub><b>GoldRush</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Googley-Classic-Blue.png"><img src="compare/ref_screenshots/Googley-Classic-Blue.png" width="200" alt="Googley-Classic-Blue"></a><br><sub><b>Googley-Classic-Blue</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Googley-Classic-Clippy.png"><img src="compare/ref_screenshots/Googley-Classic-Clippy.png" width="200" alt="Googley-Classic-Clippy"></a><br><sub><b>Googley-Classic-Clippy</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Googley-Classic-Green.png"><img src="compare/ref_screenshots/Googley-Classic-Green.png" width="200" alt="Googley-Classic-Green"></a><br><sub><b>Googley-Classic-Green</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Googley-Classic-Lime.png"><img src="compare/ref_screenshots/Googley-Classic-Lime.png" width="200" alt="Googley-Classic-Lime"></a><br><sub><b>Googley-Classic-Lime</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Googley-Classic-Orange.png"><img src="compare/ref_screenshots/Googley-Classic-Orange.png" width="200" alt="Googley-Classic-Orange"></a><br><sub><b>Googley-Classic-Orange</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Googley-Classic-Scarlet.png"><img src="compare/ref_screenshots/Googley-Classic-Scarlet.png" width="200" alt="Googley-Classic-Scarlet"></a><br><sub><b>Googley-Classic-Scarlet</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Googley-Classic-Storm.png"><img src="compare/ref_screenshots/Googley-Classic-Storm.png" width="200" alt="Googley-Classic-Storm"></a><br><sub><b>Googley-Classic-Storm</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Green Quilt.png"><img src="compare/ref_screenshots/Green Quilt.png" width="200" alt="Green Quilt"></a><br><sub><b>Green Quilt</b></sub><br><sub><em>Alex Vanderpol</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Greent2.png"><img src="compare/ref_screenshots/Greent2.png" width="200" alt="Greent2"></a><br><sub><b>Greent2</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/GreyPod3.png"><img src="compare/ref_screenshots/GreyPod3.png" width="200" alt="GreyPod3"></a><br><sub><b>GreyPod3</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/GreyT3.png"><img src="compare/ref_screenshots/GreyT3.png" width="200" alt="GreyT3"></a><br><sub><b>GreyT3</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/GreyT4.png"><img src="compare/ref_screenshots/GreyT4.png" width="200" alt="GreyT4"></a><br><sub><b>GreyT4</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/GreyT5.png"><img src="compare/ref_screenshots/GreyT5.png" width="200" alt="GreyT5"></a><br><sub><b>GreyT5</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Greyt.png"><img src="compare/ref_screenshots/Greyt.png" width="200" alt="Greyt"></a><br><sub><b>Greyt</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Greyt2.png"><img src="compare/ref_screenshots/Greyt2.png" width="200" alt="Greyt2"></a><br><sub><b>Greyt2</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/GrunEin.png"><img src="compare/ref_screenshots/GrunEin.png" width="200" alt="GrunEin"></a><br><sub><b>GrunEin</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/HandScribbleArt320.png"><img src="compare/ref_screenshots/HandScribbleArt320.png" width="200" alt="HandScribbleArt320"></a><br><sub><b>HandScribbleArt320</b></sub><br><sub><em>George Tsai</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Hazard_Dark.png"><img src="compare/ref_screenshots/Hazard_Dark.png" width="200" alt="Hazard_Dark"></a><br><sub><b>Hazard_Dark</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Hazard_Light.png"><img src="compare/ref_screenshots/Hazard_Light.png" width="200" alt="Hazard_Light"></a><br><sub><b>Hazard_Light</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/HiPodNextV6.png"><img src="compare/ref_screenshots/HiPodNextV6.png" width="200" alt="HiPodNextV6"></a><br><sub><b>HiPodNextV6</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Horizon.png"><img src="compare/ref_screenshots/Horizon.png" width="200" alt="Horizon"></a><br><sub><b>Horizon</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Housepets.png"><img src="compare/ref_screenshots/Housepets.png" width="200" alt="Housepets"></a><br><sub><b>Housepets</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Hurricane.png"><img src="compare/ref_screenshots/Hurricane.png" width="200" alt="Hurricane"></a><br><sub><b>Hurricane</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/IL2.png"><img src="compare/ref_screenshots/IL2.png" width="200" alt="IL2"></a><br><sub><b>IL2</b></sub><br><sub><em>P Poorten</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/IL2P.png"><img src="compare/ref_screenshots/IL2P.png" width="200" alt="IL2P"></a><br><sub><b>IL2P</b></sub><br><sub><em>P Poorten</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/InfoMatrix.png"><img src="compare/ref_screenshots/InfoMatrix.png" width="200" alt="InfoMatrix"></a><br><sub><b>InfoMatrix</b></sub><br><sub><em>yuuiko</em></sub></td>
  <td align="center"><a href="compare/wps_screenshots/InfoMatrix_Dark.png"><img src="compare/wps_screenshots/InfoMatrix_Dark.png" width="200" alt="InfoMatrix_Dark"></a><br><sub><b>InfoMatrix_Dark</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Inspiration2K11.png"><img src="compare/ref_screenshots/Inspiration2K11.png" width="200" alt="Inspiration2K11"></a><br><sub><b>Inspiration2K11</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Interpod.png"><img src="compare/ref_screenshots/Interpod.png" width="200" alt="Interpod"></a><br><sub><b>Interpod</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Interpod 2.png"><img src="compare/ref_screenshots/Interpod 2.png" width="200" alt="Interpod 2"></a><br><sub><b>Interpod 2</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Jive_mono.png"><img src="compare/ref_screenshots/Jive_mono.png" width="200" alt="Jive_mono"></a><br><sub><b>Jive_mono</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/KnightboxD3.png"><img src="compare/ref_screenshots/KnightboxD3.png" width="200" alt="KnightboxD3"></a><br><sub><b>KnightboxD3</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/KratoJetVP.png"><img src="compare/ref_screenshots/KratoJetVP.png" width="200" alt="KratoJetVP"></a><br><sub><b>KratoJetVP</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/wps_screenshots/Lavenia2.png"><img src="compare/wps_screenshots/Lavenia2.png" width="200" alt="Lavenia2"></a><br><sub><b>Lavenia2</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Lightning.png"><img src="compare/ref_screenshots/Lightning.png" width="200" alt="Lightning"></a><br><sub><b>Lightning</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/LookAtMe.png"><img src="compare/ref_screenshots/LookAtMe.png" width="200" alt="LookAtMe"></a><br><sub><b>LookAtMe</b></sub></td>
  <td align="center"><a href="compare/wps_screenshots/LowerThirds.v2.png"><img src="compare/wps_screenshots/LowerThirds.v2.png" width="200" alt="LowerThirds.v2"></a><br><sub><b>LowerThirds.v2</b></sub><br><sub><em>Norbert Kurzel</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/MStyle.png"><img src="compare/ref_screenshots/MStyle.png" width="200" alt="MStyle"></a><br><sub><b>MStyle</b></sub><br><sub><em>Malte Eggers</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/MacClassic.png"><img src="compare/ref_screenshots/MacClassic.png" width="200" alt="MacClassic"></a><br><sub><b>MacClassic</b></sub><br><sub><em>Billy Blair</em></sub></td>
  <td align="center"><a href="compare/wps_screenshots/MacClassic-Dark.png"><img src="compare/wps_screenshots/MacClassic-Dark.png" width="200" alt="MacClassic-Dark"></a><br><sub><b>MacClassic-Dark</b></sub><br><sub><em>Billy Blair</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Magnolia.png"><img src="compare/ref_screenshots/Magnolia.png" width="200" alt="Magnolia"></a><br><sub><b>Magnolia</b></sub><br><sub><em>P Poorten</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/MetalGear.png"><img src="compare/ref_screenshots/MetalGear.png" width="200" alt="MetalGear"></a><br><sub><b>MetalGear</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/MiPod-art1st90.png"><img src="compare/ref_screenshots/MiPod-art1st90.png" width="200" alt="MiPod-art1st90"></a><br><sub><b>MiPod-art1st90</b></sub><br><sub><em>Nicko</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/MiPod-nfo.png"><img src="compare/ref_screenshots/MiPod-nfo.png" width="200" alt="MiPod-nfo"></a><br><sub><b>MiPod-nfo</b></sub><br><sub><em>Nicko</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/MinimalX.png"><img src="compare/ref_screenshots/MinimalX.png" width="200" alt="MinimalX"></a><br><sub><b>MinimalX</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/MinimalY.png"><img src="compare/ref_screenshots/MinimalY.png" width="200" alt="MinimalY"></a><br><sub><b>MinimalY</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/ModernBox.png"><img src="compare/ref_screenshots/ModernBox.png" width="200" alt="ModernBox"></a><br><sub><b>ModernBox</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Mountain.png"><img src="compare/ref_screenshots/Mountain.png" width="200" alt="Mountain"></a><br><sub><b>Mountain</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Mountain-Fog.png"><img src="compare/ref_screenshots/Mountain-Fog.png" width="200" alt="Mountain-Fog"></a><br><sub><b>Mountain-Fog</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Narush.png"><img src="compare/ref_screenshots/Narush.png" width="200" alt="Narush"></a><br><sub><b>Narush</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Neon.png"><img src="compare/ref_screenshots/Neon.png" width="200" alt="Neon"></a><br><sub><b>Neon</b></sub><br><sub><em>P Poorten</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Neon2.png"><img src="compare/ref_screenshots/Neon2.png" width="200" alt="Neon2"></a><br><sub><b>Neon2</b></sub><br><sub><em>P Poorten</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Neon3.png"><img src="compare/ref_screenshots/Neon3.png" width="200" alt="Neon3"></a><br><sub><b>Neon3</b></sub><br><sub><em>P Poorten</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/NeonGrey.png"><img src="compare/ref_screenshots/NeonGrey.png" width="200" alt="NeonGrey"></a><br><sub><b>NeonGrey</b></sub><br><sub><em>P Poorten</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/NeonGrey2.png"><img src="compare/ref_screenshots/NeonGrey2.png" width="200" alt="NeonGrey2"></a><br><sub><b>NeonGrey2</b></sub><br><sub><em>P Poorten</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/NeonGreyMOD.png"><img src="compare/ref_screenshots/NeonGreyMOD.png" width="200" alt="NeonGreyMOD"></a><br><sub><b>NeonGreyMOD</b></sub><br><sub><em>P Poorten</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Nether.png"><img src="compare/ref_screenshots/Nether.png" width="200" alt="Nether"></a><br><sub><b>Nether</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/NewCatcherBA.png"><img src="compare/ref_screenshots/NewCatcherBA.png" width="200" alt="NewCatcherBA"></a><br><sub><b>NewCatcherBA</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/NewCatcherBB.png"><img src="compare/ref_screenshots/NewCatcherBB.png" width="200" alt="NewCatcherBB"></a><br><sub><b>NewCatcherBB</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/NewCatcherBG.png"><img src="compare/ref_screenshots/NewCatcherBG.png" width="200" alt="NewCatcherBG"></a><br><sub><b>NewCatcherBG</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/NewCatcherBlack.png"><img src="compare/ref_screenshots/NewCatcherBlack.png" width="200" alt="NewCatcherBlack"></a><br><sub><b>NewCatcherBlack</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/NewCatcherRB.png"><img src="compare/ref_screenshots/NewCatcherRB.png" width="200" alt="NewCatcherRB"></a><br><sub><b>NewCatcherRB</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/NewCatcherWB.png"><img src="compare/ref_screenshots/NewCatcherWB.png" width="200" alt="NewCatcherWB"></a><br><sub><b>NewCatcherWB</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/NewCatcherWG.png"><img src="compare/ref_screenshots/NewCatcherWG.png" width="200" alt="NewCatcherWG"></a><br><sub><b>NewCatcherWG</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/NewCatcherWP.png"><img src="compare/ref_screenshots/NewCatcherWP.png" width="200" alt="NewCatcherWP"></a><br><sub><b>NewCatcherWP</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/NewCatcherWR.png"><img src="compare/ref_screenshots/NewCatcherWR.png" width="200" alt="NewCatcherWR"></a><br><sub><b>NewCatcherWR</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/NewCatcherWT.png"><img src="compare/ref_screenshots/NewCatcherWT.png" width="200" alt="NewCatcherWT"></a><br><sub><b>NewCatcherWT</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Nightpod.png"><img src="compare/ref_screenshots/Nightpod.png" width="200" alt="Nightpod"></a><br><sub><b>Nightpod</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Nuevo.Terminal.png"><img src="compare/ref_screenshots/Nuevo.Terminal.png" width="200" alt="Nuevo.Terminal"></a><br><sub><b>Nuevo.Terminal</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/wps_screenshots/ONE_BIT_B_VFD.png"><img src="compare/wps_screenshots/ONE_BIT_B_VFD.png" width="200" alt="ONE_BIT_B_VFD"></a><br><sub><b>ONE_BIT_B_VFD</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/OP_1.png"><img src="compare/ref_screenshots/OP_1.png" width="200" alt="OP_1"></a><br><sub><b>OP_1</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/OSSA.png"><img src="compare/ref_screenshots/OSSA.png" width="200" alt="OSSA"></a><br><sub><b>OSSA</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Obsede' 2.png"><img src="compare/ref_screenshots/Obsede' 2.png" width="200" alt="Obsede' 2"></a><br><sub><b>Obsede' 2</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Obsede' minimal.png"><img src="compare/ref_screenshots/Obsede' minimal.png" width="200" alt="Obsede' minimal"></a><br><sub><b>Obsede' minimal</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/OneBitMono2.png"><img src="compare/ref_screenshots/OneBitMono2.png" width="200" alt="OneBitMono2"></a><br><sub><b>OneBitMono2</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/OneBit_OLED.png"><img src="compare/ref_screenshots/OneBit_OLED.png" width="200" alt="OneBit_OLED"></a><br><sub><b>OneBit_OLED</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Orbit.png"><img src="compare/ref_screenshots/Orbit.png" width="200" alt="Orbit"></a><br><sub><b>Orbit</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Origami.png"><img src="compare/ref_screenshots/Origami.png" width="200" alt="Origami"></a><br><sub><b>Origami</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/PI3.png"><img src="compare/ref_screenshots/PI3.png" width="200" alt="PI3"></a><br><sub><b>PI3</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/PI5.png"><img src="compare/ref_screenshots/PI5.png" width="200" alt="PI5"></a><br><sub><b>PI5</b></sub></td>
  <td align="center"><a href="compare/wps_screenshots/PUTC.png"><img src="compare/wps_screenshots/PUTC.png" width="200" alt="PUTC"></a><br><sub><b>PUTC</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Pen&Paper_plus.png"><img src="compare/ref_screenshots/Pen&Paper_plus.png" width="200" alt="Pen&Paper_plus"></a><br><sub><b>Pen&Paper_plus</b></sub><br><sub><em>Humberto Santana</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Pictures.png"><img src="compare/ref_screenshots/Pictures.png" width="200" alt="Pictures"></a><br><sub><b>Pictures</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Pixel_Computer.png"><img src="compare/ref_screenshots/Pixel_Computer.png" width="200" alt="Pixel_Computer"></a><br><sub><b>Pixel_Computer</b></sub><br><sub><em>Monica G.</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Plain&Simple.png"><img src="compare/ref_screenshots/Plain&Simple.png" width="200" alt="Plain&Simple"></a><br><sub><b>Plain&Simple</b></sub><br><sub><em>Philip Mourdjis</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/PodOne.png"><img src="compare/ref_screenshots/PodOne.png" width="200" alt="PodOne"></a><br><sub><b>PodOne</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/PodTwo.png"><img src="compare/ref_screenshots/PodTwo.png" width="200" alt="PodTwo"></a><br><sub><b>PodTwo</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/PodcastInfo.png"><img src="compare/ref_screenshots/PodcastInfo.png" width="200" alt="PodcastInfo"></a><br><sub><b>PodcastInfo</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/RBx.png"><img src="compare/ref_screenshots/RBx.png" width="200" alt="RBx"></a><br><sub><b>RBx</b></sub><br><sub><em>Hamish Forbes</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/RBxb.png"><img src="compare/ref_screenshots/RBxb.png" width="200" alt="RBxb"></a><br><sub><b>RBxb</b></sub><br><sub><em>Hamish Forbes</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/RED.png"><img src="compare/ref_screenshots/RED.png" width="200" alt="RED"></a><br><sub><b>RED</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Red Quilt.png"><img src="compare/ref_screenshots/Red Quilt.png" width="200" alt="Red Quilt"></a><br><sub><b>Red Quilt</b></sub><br><sub><em>Alex Vanderpol</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Redline320.png"><img src="compare/ref_screenshots/Redline320.png" width="200" alt="Redline320"></a><br><sub><b>Redline320</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Redt.png"><img src="compare/ref_screenshots/Redt.png" width="200" alt="Redt"></a><br><sub><b>Redt</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/ReduxReduxGreen.png"><img src="compare/ref_screenshots/ReduxReduxGreen.png" width="200" alt="ReduxReduxGreen"></a><br><sub><b>ReduxReduxGreen</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Rhombic-Gold.png"><img src="compare/ref_screenshots/Rhombic-Gold.png" width="200" alt="Rhombic-Gold"></a><br><sub><b>Rhombic-Gold</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Rhombic-Green.png"><img src="compare/ref_screenshots/Rhombic-Green.png" width="200" alt="Rhombic-Green"></a><br><sub><b>Rhombic-Green</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Rhombic-Red.png"><img src="compare/ref_screenshots/Rhombic-Red.png" width="200" alt="Rhombic-Red"></a><br><sub><b>Rhombic-Red</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Road.png"><img src="compare/ref_screenshots/Road.png" width="200" alt="Road"></a><br><sub><b>Road</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/RockDSi.png"><img src="compare/ref_screenshots/RockDSi.png" width="200" alt="RockDSi"></a><br><sub><b>RockDSi</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/RockFlow.png"><img src="compare/ref_screenshots/RockFlow.png" width="200" alt="RockFlow"></a><br><sub><b>RockFlow</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Rock_Beats.png"><img src="compare/ref_screenshots/Rock_Beats.png" width="200" alt="Rock_Beats"></a><br><sub><b>Rock_Beats</b></sub><br><sub><em>Alex Mayer</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Rockbox Modern.png"><img src="compare/ref_screenshots/Rockbox Modern.png" width="200" alt="Rockbox Modern"></a><br><sub><b>Rockbox Modern</b></sub><br><sub><em>Alex Vanderpol</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Rockboxed.png"><img src="compare/ref_screenshots/Rockboxed.png" width="200" alt="Rockboxed"></a><br><sub><b>Rockboxed</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Rocker_Alt.png"><img src="compare/ref_screenshots/Rocker_Alt.png" width="200" alt="Rocker_Alt"></a><br><sub><b>Rocker_Alt</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Rockster.png"><img src="compare/ref_screenshots/Rockster.png" width="200" alt="Rockster"></a><br><sub><b>Rockster</b></sub><br><sub><em>Thanos Tsakiris</em></sub></td>
  <td align="center"><a href="compare/wps_screenshots/RocksterBlue.png"><img src="compare/wps_screenshots/RocksterBlue.png" width="200" alt="RocksterBlue"></a><br><sub><b>RocksterBlue</b></sub><br><sub><em>Thanos Tsakiris</em></sub></td>
  <td align="center"><a href="compare/wps_screenshots/RocksterGreen.png"><img src="compare/wps_screenshots/RocksterGreen.png" width="200" alt="RocksterGreen"></a><br><sub><b>RocksterGreen</b></sub><br><sub><em>Thanos Tsakiris</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Romanetto.png"><img src="compare/ref_screenshots/Romanetto.png" width="200" alt="Romanetto"></a><br><sub><b>Romanetto</b></sub><br><sub><em>Roman Stedronsky</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/wps_screenshots/Romanettog.png"><img src="compare/wps_screenshots/Romanettog.png" width="200" alt="Romanettog"></a><br><sub><b>Romanettog</b></sub><br><sub><em>Roman Stedronsky</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Romanettor.png"><img src="compare/ref_screenshots/Romanettor.png" width="200" alt="Romanettor"></a><br><sub><b>Romanettor</b></sub><br><sub><em>Roman Stedronsky</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/SKIDMARK.png"><img src="compare/ref_screenshots/SKIDMARK.png" width="200" alt="SKIDMARK"></a><br><sub><b>SKIDMARK</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/SNARTY.png"><img src="compare/ref_screenshots/SNARTY.png" width="200" alt="SNARTY"></a><br><sub><b>SNARTY</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/SNAZZ.png"><img src="compare/ref_screenshots/SNAZZ.png" width="200" alt="SNAZZ"></a><br><sub><b>SNAZZ</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/SNAZZ2.png"><img src="compare/ref_screenshots/SNAZZ2.png" width="200" alt="SNAZZ2"></a><br><sub><b>SNAZZ2</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/SNAZZ3.png"><img src="compare/ref_screenshots/SNAZZ3.png" width="200" alt="SNAZZ3"></a><br><sub><b>SNAZZ3</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/SNAZZ3_i18n.png"><img src="compare/ref_screenshots/SNAZZ3_i18n.png" width="200" alt="SNAZZ3_i18n"></a><br><sub><b>SNAZZ3_i18n</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/SNAZZPKT.png"><img src="compare/ref_screenshots/SNAZZPKT.png" width="200" alt="SNAZZPKT"></a><br><sub><b>SNAZZPKT</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/SNAZZY.png"><img src="compare/ref_screenshots/SNAZZY.png" width="200" alt="SNAZZY"></a><br><sub><b>SNAZZY</b></sub></td>
  <td align="center"><a href="compare/wps_screenshots/SNAZx90.png"><img src="compare/wps_screenshots/SNAZx90.png" width="200" alt="SNAZx90"></a><br><sub><b>SNAZx90</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/SPAZZ.png"><img src="compare/ref_screenshots/SPAZZ.png" width="200" alt="SPAZZ"></a><br><sub><b>SPAZZ</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Satellite.png"><img src="compare/ref_screenshots/Satellite.png" width="200" alt="Satellite"></a><br><sub><b>Satellite</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/SeaSky.png"><img src="compare/ref_screenshots/SeaSky.png" width="200" alt="SeaSky"></a><br><sub><b>SeaSky</b></sub></td>
  <td align="center"><a href="compare/wps_screenshots/SentinelAA.png"><img src="compare/wps_screenshots/SentinelAA.png" width="200" alt="SentinelAA"></a><br><sub><b>SentinelAA</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/ShadesOfBlack.png"><img src="compare/ref_screenshots/ShadesOfBlack.png" width="200" alt="ShadesOfBlack"></a><br><sub><b>ShadesOfBlack</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Simple_Blue.png"><img src="compare/ref_screenshots/Simple_Blue.png" width="200" alt="Simple_Blue"></a><br><sub><b>Simple_Blue</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Slatey.png"><img src="compare/ref_screenshots/Slatey.png" width="200" alt="Slatey"></a><br><sub><b>Slatey</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Slatey2.png"><img src="compare/ref_screenshots/Slatey2.png" width="200" alt="Slatey2"></a><br><sub><b>Slatey2</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Slatey3.png"><img src="compare/ref_screenshots/Slatey3.png" width="200" alt="Slatey3"></a><br><sub><b>Slatey3</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Slatey4.png"><img src="compare/ref_screenshots/Slatey4.png" width="200" alt="Slatey4"></a><br><sub><b>Slatey4</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Slatey5.png"><img src="compare/ref_screenshots/Slatey5.png" width="200" alt="Slatey5"></a><br><sub><b>Slatey5</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/SlateyPod.png"><img src="compare/ref_screenshots/SlateyPod.png" width="200" alt="SlateyPod"></a><br><sub><b>SlateyPod</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/SlateyPod2.png"><img src="compare/ref_screenshots/SlateyPod2.png" width="200" alt="SlateyPod2"></a><br><sub><b>SlateyPod2</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/SlateyPod3.png"><img src="compare/ref_screenshots/SlateyPod3.png" width="200" alt="SlateyPod3"></a><br><sub><b>SlateyPod3</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/SlateyPod4.png"><img src="compare/ref_screenshots/SlateyPod4.png" width="200" alt="SlateyPod4"></a><br><sub><b>SlateyPod4</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/SlateyPod5.png"><img src="compare/ref_screenshots/SlateyPod5.png" width="200" alt="SlateyPod5"></a><br><sub><b>SlateyPod5</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/SlidersInv.png"><img src="compare/ref_screenshots/SlidersInv.png" width="200" alt="SlidersInv"></a><br><sub><b>SlidersInv</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Snappy.png"><img src="compare/ref_screenshots/Snappy.png" width="200" alt="Snappy"></a><br><sub><b>Snappy</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/SnartyJPMod.png"><img src="compare/ref_screenshots/SnartyJPMod.png" width="200" alt="SnartyJPMod"></a><br><sub><b>SnartyJPMod</b></sub></td>
  <td align="center"><a href="compare/wps_screenshots/Snowoasis_Y1.png"><img src="compare/wps_screenshots/Snowoasis_Y1.png" width="200" alt="Snowoasis_Y1"></a><br><sub><b>Snowoasis_Y1</b></sub><br><sub><em>Carlos Pixel</em></sub></td>
  <td align="center"><a href="compare/wps_screenshots/Snowoasis_Y1_DARK.png"><img src="compare/wps_screenshots/Snowoasis_Y1_DARK.png" width="200" alt="Snowoasis_Y1_DARK"></a><br><sub><b>Snowoasis_Y1_DARK</b></sub><br><sub><em>Carlos Pixel</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/wps_screenshots/Snowoasis_Y1_Sports.png"><img src="compare/wps_screenshots/Snowoasis_Y1_Sports.png" width="200" alt="Snowoasis_Y1_Sports"></a><br><sub><b>Snowoasis_Y1_Sports</b></sub><br><sub><em>Carlos Pixel</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/SpartanBlack.png"><img src="compare/ref_screenshots/SpartanBlack.png" width="200" alt="SpartanBlack"></a><br><sub><b>SpartanBlack</b></sub><br><sub><em>Humberto Santana</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Starfield.png"><img src="compare/ref_screenshots/Starfield.png" width="200" alt="Starfield"></a><br><sub><b>Starfield</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Theme X-AA.png"><img src="compare/ref_screenshots/Theme X-AA.png" width="200" alt="Theme X-AA"></a><br><sub><b>Theme X-AA</b></sub><br><sub><em>Album Art mod: ryan2632	orig</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/ThinBasic.png"><img src="compare/ref_screenshots/ThinBasic.png" width="200" alt="ThinBasic"></a><br><sub><b>ThinBasic</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Tubes.png"><img src="compare/ref_screenshots/Tubes.png" width="200" alt="Tubes"></a><br><sub><b>Tubes</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/TwoForty.png"><img src="compare/ref_screenshots/TwoForty.png" width="200" alt="TwoForty"></a><br><sub><b>TwoForty</b></sub><br><sub><em>P Poorten</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/TwoForty2.png"><img src="compare/ref_screenshots/TwoForty2.png" width="200" alt="TwoForty2"></a><br><sub><b>TwoForty2</b></sub><br><sub><em>P Poorten</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/TwoForty3.png"><img src="compare/ref_screenshots/TwoForty3.png" width="200" alt="TwoForty3"></a><br><sub><b>TwoForty3</b></sub><br><sub><em>P Poorten</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/TwoForty4.png"><img src="compare/ref_screenshots/TwoForty4.png" width="200" alt="TwoForty4"></a><br><sub><b>TwoForty4</b></sub><br><sub><em>P Poorten</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Ultima.png"><img src="compare/ref_screenshots/Ultima.png" width="200" alt="Ultima"></a><br><sub><b>Ultima</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Vaders.png"><img src="compare/ref_screenshots/Vaders.png" width="200" alt="Vaders"></a><br><sub><b>Vaders</b></sub><br><sub><em>P Poorten</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/VerginaSun.png"><img src="compare/ref_screenshots/VerginaSun.png" width="200" alt="VerginaSun"></a><br><sub><b>VerginaSun</b></sub><br><sub><em>Richard Nease</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Vintage_Cassette.png"><img src="compare/ref_screenshots/Vintage_Cassette.png" width="200" alt="Vintage_Cassette"></a><br><sub><b>Vintage_Cassette</b></sub><br><sub><em>Carlos Pixel</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Walkman_Sports.png"><img src="compare/ref_screenshots/Walkman_Sports.png" width="200" alt="Walkman_Sports"></a><br><sub><b>Walkman_Sports</b></sub><br><sub><em>Carlos Pixel</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/WhiteAndGrey.png"><img src="compare/ref_screenshots/WhiteAndGrey.png" width="200" alt="WhiteAndGrey"></a><br><sub><b>WhiteAndGrey</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Widenight.png"><img src="compare/ref_screenshots/Widenight.png" width="200" alt="Widenight"></a><br><sub><b>Widenight</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Widepod.png"><img src="compare/ref_screenshots/Widepod.png" width="200" alt="Widepod"></a><br><sub><b>Widepod</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Widescreen.png"><img src="compare/ref_screenshots/Widescreen.png" width="200" alt="Widescreen"></a><br><sub><b>Widescreen</b></sub><br><sub><em>Humberto Santana</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Winterdark.png"><img src="compare/ref_screenshots/Winterdark.png" width="200" alt="Winterdark"></a><br><sub><b>Winterdark</b></sub><br><sub><em>Ross Thompson</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/Wisp.png"><img src="compare/ref_screenshots/Wisp.png" width="200" alt="Wisp"></a><br><sub><b>Wisp</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/Woods.png"><img src="compare/ref_screenshots/Woods.png" width="200" alt="Woods"></a><br><sub><b>Woods</b></sub></td>
  <td align="center"><a href="compare/wps_screenshots/XLRed.png"><img src="compare/wps_screenshots/XLRed.png" width="200" alt="XLRed"></a><br><sub><b>XLRed</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/XP.png"><img src="compare/ref_screenshots/XP.png" width="200" alt="XP"></a><br><sub><b>XP</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/YourChoice.png"><img src="compare/ref_screenshots/YourChoice.png" width="200" alt="YourChoice"></a><br><sub><b>YourChoice</b></sub><br><sub><em>MacBack</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/aberrockv2.png"><img src="compare/ref_screenshots/aberrockv2.png" width="200" alt="aberrockv2"></a><br><sub><b>aberrockv2</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/adwaitapod.png"><img src="compare/ref_screenshots/adwaitapod.png" width="200" alt="adwaitapod"></a><br><sub><b>adwaitapod</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/adwaitapod_dark.png"><img src="compare/ref_screenshots/adwaitapod_dark.png" width="200" alt="adwaitapod_dark"></a><br><sub><b>adwaitapod_dark</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/adwaitapod_dark_simplified.png"><img src="compare/ref_screenshots/adwaitapod_dark_simplified.png" width="200" alt="adwaitapod_dark_simplified"></a><br><sub><b>adwaitapod_dark_simplified</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/adwaitapod_simplified.png"><img src="compare/ref_screenshots/adwaitapod_simplified.png" width="200" alt="adwaitapod_simplified"></a><br><sub><b>adwaitapod_simplified</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/alternative.png"><img src="compare/ref_screenshots/alternative.png" width="200" alt="alternative"></a><br><sub><b>alternative</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/alternative2.png"><img src="compare/ref_screenshots/alternative2.png" width="200" alt="alternative2"></a><br><sub><b>alternative2</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/alternative2r.png"><img src="compare/ref_screenshots/alternative2r.png" width="200" alt="alternative2r"></a><br><sub><b>alternative2r</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/amabee.png"><img src="compare/ref_screenshots/amabee.png" width="200" alt="amabee"></a><br><sub><b>amabee</b></sub><br><sub><em>CrOcO</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/amarok_lite.png"><img src="compare/ref_screenshots/amarok_lite.png" width="200" alt="amarok_lite"></a><br><sub><b>amarok_lite</b></sub><br><sub><em>Aurora Wong</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/amusicpodds.png"><img src="compare/ref_screenshots/amusicpodds.png" width="200" alt="amusicpodds"></a><br><sub><b>amusicpodds</b></sub><br><sub><em>David Barkan</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/arboxWidgets.png"><img src="compare/ref_screenshots/arboxWidgets.png" width="200" alt="arboxWidgets"></a><br><sub><b>arboxWidgets</b></sub><br><sub><em>Humberto Santana</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/aroundthelake.png"><img src="compare/ref_screenshots/aroundthelake.png" width="200" alt="aroundthelake"></a><br><sub><b>aroundthelake</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/arrows.png"><img src="compare/ref_screenshots/arrows.png" width="200" alt="arrows"></a><br><sub><b>arrows</b></sub><br><sub><em>david_randler@web.de</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/arrowsBlue.png"><img src="compare/ref_screenshots/arrowsBlue.png" width="200" alt="arrowsBlue"></a><br><sub><b>arrowsBlue</b></sub><br><sub><em>david_randler@web.de</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/bill-2019.png"><img src="compare/ref_screenshots/bill-2019.png" width="200" alt="bill-2019"></a><br><sub><b>bill-2019</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/bill-2020.png"><img src="compare/ref_screenshots/bill-2020.png" width="200" alt="bill-2020"></a><br><sub><b>bill-2020</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/bloodbox.png"><img src="compare/ref_screenshots/bloodbox.png" width="200" alt="bloodbox"></a><br><sub><b>bloodbox</b></sub><br><sub><em>Poodlemastah</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/blue-mood.png"><img src="compare/ref_screenshots/blue-mood.png" width="200" alt="blue-mood"></a><br><sub><b>blue-mood</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/blue_glow_v2.png"><img src="compare/ref_screenshots/blue_glow_v2.png" width="200" alt="blue_glow_v2"></a><br><sub><b>blue_glow_v2</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/blue_sea.png"><img src="compare/ref_screenshots/blue_sea.png" width="200" alt="blue_sea"></a><br><sub><b>blue_sea</b></sub><br><sub><em>P Poorten</em></sub></td>
  <td align="center"><a href="compare/wps_screenshots/boeselhack_v320.png"><img src="compare/wps_screenshots/boeselhack_v320.png" width="200" alt="boeselhack_v320"></a><br><sub><b>boeselhack_v320</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/boofers.png"><img src="compare/ref_screenshots/boofers.png" width="200" alt="boofers"></a><br><sub><b>boofers</b></sub><br><sub><em>Vitaliy Sharykin</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/boombox.png"><img src="compare/ref_screenshots/boombox.png" width="200" alt="boombox"></a><br><sub><b>boombox</b></sub><br><sub><em>Sockbox</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/boxes2.png"><img src="compare/ref_screenshots/boxes2.png" width="200" alt="boxes2"></a><br><sub><b>boxes2</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/breezepod_dark.png"><img src="compare/ref_screenshots/breezepod_dark.png" width="200" alt="breezepod_dark"></a><br><sub><b>breezepod_dark</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/breezepod_light.png"><img src="compare/ref_screenshots/breezepod_light.png" width="200" alt="breezepod_light"></a><br><sub><b>breezepod_light</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/brushedmetal.png"><img src="compare/ref_screenshots/brushedmetal.png" width="200" alt="brushedmetal"></a><br><sub><b>brushedmetal</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/brushedmetal_alt.png"><img src="compare/ref_screenshots/brushedmetal_alt.png" width="200" alt="brushedmetal_alt"></a><br><sub><b>brushedmetal_alt</b></sub><br><sub><em>Corey - blackthunder42</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/bunnyPod.png"><img src="compare/ref_screenshots/bunnyPod.png" width="200" alt="bunnyPod"></a><br><sub><b>bunnyPod</b></sub><br><sub><em>Monica G.</em></sub></td>
  <td align="center"><a href="compare/wps_screenshots/cBrownPlastic_aware.png"><img src="compare/wps_screenshots/cBrownPlastic_aware.png" width="200" alt="cBrownPlastic_aware"></a><br><sub><b>cBrownPlastic_aware</b></sub><br><sub><em>Carl Slomowitz</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/cabbiev2++.png"><img src="compare/ref_screenshots/cabbiev2++.png" width="200" alt="cabbiev2++"></a><br><sub><b>cabbiev2++</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/cabbiev21mod.png"><img src="compare/ref_screenshots/cabbiev21mod.png" width="200" alt="cabbiev21mod"></a><br><sub><b>cabbiev21mod</b></sub></td>
  <td align="center"><a href="compare/wps_screenshots/cabbiev3.png"><img src="compare/wps_screenshots/cabbiev3.png" width="200" alt="cabbiev3"></a><br><sub><b>cabbiev3</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/cabbiev4.png"><img src="compare/ref_screenshots/cabbiev4.png" width="200" alt="cabbiev4"></a><br><sub><b>cabbiev4</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/carbon_plus.png"><img src="compare/ref_screenshots/carbon_plus.png" width="200" alt="carbon_plus"></a><br><sub><b>carbon_plus</b></sub><br><sub><em>Michael Park</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/carbon_plus_A.png"><img src="compare/ref_screenshots/carbon_plus_A.png" width="200" alt="carbon_plus_A"></a><br><sub><b>carbon_plus_A</b></sub><br><sub><em>Michael Park</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/carbon_plus_BigAA_unicode_bright.png"><img src="compare/ref_screenshots/carbon_plus_BigAA_unicode_bright.png" width="200" alt="carbon_plus_BigAA_unicode_bright"></a><br><sub><b>carbon_plus_BigAA_unicode_bright</b></sub><br><sub><em>Michael Park 2015</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/citrate.png"><img src="compare/ref_screenshots/citrate.png" width="200" alt="citrate"></a><br><sub><b>citrate</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/cni_aquamarine.png"><img src="compare/ref_screenshots/cni_aquamarine.png" width="200" alt="cni_aquamarine"></a><br><sub><b>cni_aquamarine</b></sub><br><sub><em>G. Dicky Cheezums III</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/cni_bluesheen.png"><img src="compare/ref_screenshots/cni_bluesheen.png" width="200" alt="cni_bluesheen"></a><br><sub><b>cni_bluesheen</b></sub><br><sub><em>G. Dicky Cheezums III</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/cni_copper.png"><img src="compare/ref_screenshots/cni_copper.png" width="200" alt="cni_copper"></a><br><sub><b>cni_copper</b></sub><br><sub><em>G. Dicky Cheezums III</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/cni_peaches.png"><img src="compare/ref_screenshots/cni_peaches.png" width="200" alt="cni_peaches"></a><br><sub><b>cni_peaches</b></sub><br><sub><em>G. Dicky Cheezums III</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/wps_screenshots/cni_strawberriesandcream.png"><img src="compare/wps_screenshots/cni_strawberriesandcream.png" width="200" alt="cni_strawberriesandcream"></a><br><sub><b>cni_strawberriesandcream</b></sub><br><sub><em>G. Dicky Cheezums III</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/cread.png"><img src="compare/ref_screenshots/cread.png" width="200" alt="cread"></a><br><sub><b>cread</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/crowPod.png"><img src="compare/ref_screenshots/crowPod.png" width="200" alt="crowPod"></a><br><sub><b>crowPod</b></sub><br><sub><em>Monica G.</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/dark_lines2.png"><img src="compare/ref_screenshots/dark_lines2.png" width="200" alt="dark_lines2"></a><br><sub><b>dark_lines2</b></sub><br><sub><em>lisivaser@gmail.com</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/deep_sea.png"><img src="compare/ref_screenshots/deep_sea.png" width="200" alt="deep_sea"></a><br><sub><b>deep_sea</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/die-bahn.png"><img src="compare/ref_screenshots/die-bahn.png" width="200" alt="die-bahn"></a><br><sub><b>die-bahn</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/digitalRedux.png"><img src="compare/ref_screenshots/digitalRedux.png" width="200" alt="digitalRedux"></a><br><sub><b>digitalRedux</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/digitalReduxDetox.png"><img src="compare/ref_screenshots/digitalReduxDetox.png" width="200" alt="digitalReduxDetox"></a><br><sub><b>digitalReduxDetox</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/dolcemente.png"><img src="compare/ref_screenshots/dolcemente.png" width="200" alt="dolcemente"></a><br><sub><b>dolcemente</b></sub><br><sub><em>Eamon Halpin</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/dolcemente2.png"><img src="compare/ref_screenshots/dolcemente2.png" width="200" alt="dolcemente2"></a><br><sub><b>dolcemente2</b></sub><br><sub><em>Eamon Halpin</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/dst.png"><img src="compare/ref_screenshots/dst.png" width="200" alt="dst"></a><br><sub><b>dst</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/dst_dark.png"><img src="compare/ref_screenshots/dst_dark.png" width="200" alt="dst_dark"></a><br><sub><b>dst_dark</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/wps_screenshots/e200_Steel_2.0.png"><img src="compare/wps_screenshots/e200_Steel_2.0.png" width="200" alt="e200_Steel_2.0"></a><br><sub><b>e200_Steel_2.0</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/emandem.png"><img src="compare/ref_screenshots/emandem.png" width="200" alt="emandem"></a><br><sub><b>emandem</b></sub><br><sub><em>Phil Dennison</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/entune_audio.png"><img src="compare/ref_screenshots/entune_audio.png" width="200" alt="entune_audio"></a><br><sub><b>entune_audio</b></sub><br><sub><em>Monica G.</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/entune_audio_ext_font.png"><img src="compare/ref_screenshots/entune_audio_ext_font.png" width="200" alt="entune_audio_ext_font"></a><br><sub><b>entune_audio_ext_font</b></sub><br><sub><em>Monica G.</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/failsafe-extended.png"><img src="compare/ref_screenshots/failsafe-extended.png" width="200" alt="failsafe-extended"></a><br><sub><b>failsafe-extended</b></sub><br><sub><em>Tim4c</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/film.png"><img src="compare/ref_screenshots/film.png" width="200" alt="film"></a><br><sub><b>film</b></sub><br><sub><em>Rob Schmersel</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/flames.png"><img src="compare/ref_screenshots/flames.png" width="200" alt="flames"></a><br><sub><b>flames</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/glassnshadowsb.png"><img src="compare/ref_screenshots/glassnshadowsb.png" width="200" alt="glassnshadowsb"></a><br><sub><b>glassnshadowsb</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/glassnshadowsg.png"><img src="compare/ref_screenshots/glassnshadowsg.png" width="200" alt="glassnshadowsg"></a><br><sub><b>glassnshadowsg</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/glassnshadowso.png"><img src="compare/ref_screenshots/glassnshadowso.png" width="200" alt="glassnshadowso"></a><br><sub><b>glassnshadowso</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/glassnshadowsr.png"><img src="compare/ref_screenshots/glassnshadowsr.png" width="200" alt="glassnshadowsr"></a><br><sub><b>glassnshadowsr</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/goldSpark.png"><img src="compare/ref_screenshots/goldSpark.png" width="200" alt="goldSpark"></a><br><sub><b>goldSpark</b></sub><br><sub><em>Marc Douglas Bookmeyer</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/green.png"><img src="compare/ref_screenshots/green.png" width="200" alt="green"></a><br><sub><b>green</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/green_circuit.png"><img src="compare/ref_screenshots/green_circuit.png" width="200" alt="green_circuit"></a><br><sub><b>green_circuit</b></sub><br><sub><em>P Poorten</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/green_glow.png"><img src="compare/ref_screenshots/green_glow.png" width="200" alt="green_glow"></a><br><sub><b>green_glow</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/grunge.png"><img src="compare/ref_screenshots/grunge.png" width="200" alt="grunge"></a><br><sub><b>grunge</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/grunge-tz.png"><img src="compare/ref_screenshots/grunge-tz.png" width="200" alt="grunge-tz"></a><br><sub><b>grunge-tz</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/haZZard.png"><img src="compare/ref_screenshots/haZZard.png" width="200" alt="haZZard"></a><br><sub><b>haZZard</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/haZZard2020.png"><img src="compare/ref_screenshots/haZZard2020.png" width="200" alt="haZZard2020"></a><br><sub><b>haZZard2020</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/iBox.png"><img src="compare/ref_screenshots/iBox.png" width="200" alt="iBox"></a><br><sub><b>iBox</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/iClassic.png"><img src="compare/ref_screenshots/iClassic.png" width="200" alt="iClassic"></a><br><sub><b>iClassic</b></sub><br><sub><em>Humberto Santana</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/iClassic-Square.png"><img src="compare/ref_screenshots/iClassic-Square.png" width="200" alt="iClassic-Square"></a><br><sub><b>iClassic-Square</b></sub><br><sub><em>Humberto Santana</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/iClassic_Dark.png"><img src="compare/ref_screenshots/iClassic_Dark.png" width="200" alt="iClassic_Dark"></a><br><sub><b>iClassic_Dark</b></sub><br><sub><em>CarlosPixel</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/iClean.png"><img src="compare/ref_screenshots/iClean.png" width="200" alt="iClean"></a><br><sub><b>iClean</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/iDark.png"><img src="compare/ref_screenshots/iDark.png" width="200" alt="iDark"></a><br><sub><b>iDark</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/iFLX.png"><img src="compare/ref_screenshots/iFLX.png" width="200" alt="iFLX"></a><br><sub><b>iFLX</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/iLike.png"><img src="compare/ref_screenshots/iLike.png" width="200" alt="iLike"></a><br><sub><b>iLike</b></sub><br><sub><em>Alan Brito</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/iLike 360 Dark.png"><img src="compare/ref_screenshots/iLike 360 Dark.png" width="200" alt="iLike 360 Dark"></a><br><sub><b>iLike 360 Dark</b></sub><br><sub><em>Alan Brito</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/iMMXX.png"><img src="compare/ref_screenshots/iMMXX.png" width="200" alt="iMMXX"></a><br><sub><b>iMMXX</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/iPhosha-v1.1.png"><img src="compare/ref_screenshots/iPhosha-v1.1.png" width="200" alt="iPhosha-v1.1"></a><br><sub><b>iPhosha-v1.1</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/iPod-reFresh-four.png"><img src="compare/ref_screenshots/iPod-reFresh-four.png" width="200" alt="iPod-reFresh-four"></a><br><sub><b>iPod-reFresh-four</b></sub><br><sub><em>dr3am.r</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/iPod-reFresh-one.png"><img src="compare/ref_screenshots/iPod-reFresh-one.png" width="200" alt="iPod-reFresh-one"></a><br><sub><b>iPod-reFresh-one</b></sub><br><sub><em>dr3am.r</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/iPod-reFresh-three.png"><img src="compare/ref_screenshots/iPod-reFresh-three.png" width="200" alt="iPod-reFresh-three"></a><br><sub><b>iPod-reFresh-three</b></sub><br><sub><em>dr3am.r</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/iPod-reFresh-two.png"><img src="compare/ref_screenshots/iPod-reFresh-two.png" width="200" alt="iPod-reFresh-two"></a><br><sub><b>iPod-reFresh-two</b></sub><br><sub><em>dr3am.r</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/iPodOS.png"><img src="compare/ref_screenshots/iPodOS.png" width="200" alt="iPodOS"></a><br><sub><b>iPodOS</b></sub><br><sub><em>churbum</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/iPodUbuntu.png"><img src="compare/ref_screenshots/iPodUbuntu.png" width="200" alt="iPodUbuntu"></a><br><sub><b>iPodUbuntu</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/iPone.png"><img src="compare/ref_screenshots/iPone.png" width="200" alt="iPone"></a><br><sub><b>iPone</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/iRB_Classic.png"><img src="compare/ref_screenshots/iRB_Classic.png" width="200" alt="iRB_Classic"></a><br><sub><b>iRB_Classic</b></sub><br><sub><em>IRD</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/iRB_Video.png"><img src="compare/ref_screenshots/iRB_Video.png" width="200" alt="iRB_Video"></a><br><sub><b>iRB_Video</b></sub><br><sub><em>IRD</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/iVideo.png"><img src="compare/ref_screenshots/iVideo.png" width="200" alt="iVideo"></a><br><sub><b>iVideo</b></sub><br><sub><em>Humberto Santana</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/iVideoDark.png"><img src="compare/ref_screenshots/iVideoDark.png" width="200" alt="iVideoDark"></a><br><sub><b>iVideoDark</b></sub><br><sub><em>Ivan Fadeev</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/ipodmod.png"><img src="compare/ref_screenshots/ipodmod.png" width="200" alt="ipodmod"></a><br><sub><b>ipodmod</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/ipodmod2.png"><img src="compare/ref_screenshots/ipodmod2.png" width="200" alt="ipodmod2"></a><br><sub><b>ipodmod2</b></sub><br><sub><em>KaosNews</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/ipodmod3blk.png"><img src="compare/ref_screenshots/ipodmod3blk.png" width="200" alt="ipodmod3blk"></a><br><sub><b>ipodmod3blk</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/ipodmod3blkFixed.png"><img src="compare/ref_screenshots/ipodmod3blkFixed.png" width="200" alt="ipodmod3blkFixed"></a><br><sub><b>ipodmod3blkFixed</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/ipodmodblk.png"><img src="compare/ref_screenshots/ipodmodblk.png" width="200" alt="ipodmodblk"></a><br><sub><b>ipodmodblk</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/iris.png"><img src="compare/ref_screenshots/iris.png" width="200" alt="iris"></a><br><sub><b>iris</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/iris-dawn.png"><img src="compare/ref_screenshots/iris-dawn.png" width="200" alt="iris-dawn"></a><br><sub><b>iris-dawn</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/iris-morning.png"><img src="compare/ref_screenshots/iris-morning.png" width="200" alt="iris-morning"></a><br><sub><b>iris-morning</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/iris-night.png"><img src="compare/ref_screenshots/iris-night.png" width="200" alt="iris-night"></a><br><sub><b>iris-night</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/jack_albumart.png"><img src="compare/ref_screenshots/jack_albumart.png" width="200" alt="jack_albumart"></a><br><sub><b>jack_albumart</b></sub></td>
  <td align="center"><a href="compare/wps_screenshots/jedi.png"><img src="compare/wps_screenshots/jedi.png" width="200" alt="jedi"></a><br><sub><b>jedi</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/wps_screenshots/kiss.png"><img src="compare/wps_screenshots/kiss.png" width="200" alt="kiss"></a><br><sub><b>kiss</b></sub></td>
  <td align="center"><a href="compare/wps_screenshots/kissv2.png"><img src="compare/wps_screenshots/kissv2.png" width="200" alt="kissv2"></a><br><sub><b>kissv2</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/kullah-fool.png"><img src="compare/ref_screenshots/kullah-fool.png" width="200" alt="kullah-fool"></a><br><sub><b>kullah-fool</b></sub><br><sub><em>G. Dicky Cheezums III</em></sub></td>
  <td align="center"><a href="compare/wps_screenshots/kyo-rocked-blue.png"><img src="compare/wps_screenshots/kyo-rocked-blue.png" width="200" alt="kyo-rocked-blue"></a><br><sub><b>kyo-rocked-blue</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/kyo-rocked-green.png"><img src="compare/ref_screenshots/kyo-rocked-green.png" width="200" alt="kyo-rocked-green"></a><br><sub><b>kyo-rocked-green</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/lebellium_Samsung-like.png"><img src="compare/ref_screenshots/lebellium_Samsung-like.png" width="200" alt="lebellium_Samsung-like"></a><br><sub><b>lebellium_Samsung-like</b></sub><br><sub><em>Ludovic Jakimon</em></sub></td>
  <td align="center"><a href="compare/wps_screenshots/light_and_simple.png"><img src="compare/wps_screenshots/light_and_simple.png" width="200" alt="light_and_simple"></a><br><sub><b>light_and_simple</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/macLike.png"><img src="compare/ref_screenshots/macLike.png" width="200" alt="macLike"></a><br><sub><b>macLike</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/material.png"><img src="compare/ref_screenshots/material.png" width="200" alt="material"></a><br><sub><b>material</b></sub><br><sub><em>Roman Levkin</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/miXtheme.png"><img src="compare/ref_screenshots/miXtheme.png" width="200" alt="miXtheme"></a><br><sub><b>miXtheme</b></sub><br><sub><em>Erik Bergström</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/minecraft-cherry.png"><img src="compare/ref_screenshots/minecraft-cherry.png" width="200" alt="minecraft-cherry"></a><br><sub><b>minecraft-cherry</b></sub><br><sub><em>https://github.com/Mandy-cyb</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/minecraft-nether.png"><img src="compare/ref_screenshots/minecraft-nether.png" width="200" alt="minecraft-nether"></a><br><sub><b>minecraft-nether</b></sub><br><sub><em>https://github.com/Mandy-cyb</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/minecraft-plains.png"><img src="compare/ref_screenshots/minecraft-plains.png" width="200" alt="minecraft-plains"></a><br><sub><b>minecraft-plains</b></sub><br><sub><em>https://github.com/Mandy-cyb</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/minimal_RTCsync.png"><img src="compare/ref_screenshots/minimal_RTCsync.png" width="200" alt="minimal_RTCsync"></a><br><sub><b>minimal_RTCsync</b></sub><br><sub><em>Monica G.</em></sub></td>
  <td align="center"><a href="compare/wps_screenshots/minimal_retro.png"><img src="compare/wps_screenshots/minimal_retro.png" width="200" alt="minimal_retro"></a><br><sub><b>minimal_retro</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/moribund.png"><img src="compare/ref_screenshots/moribund.png" width="200" alt="moribund"></a><br><sub><b>moribund</b></sub><br><sub><em>Corey - blackthunder42</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/moribund2.png"><img src="compare/ref_screenshots/moribund2.png" width="200" alt="moribund2"></a><br><sub><b>moribund2</b></sub><br><sub><em>Corey - blackthunder42</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/muchinfo.png"><img src="compare/ref_screenshots/muchinfo.png" width="200" alt="muchinfo"></a><br><sub><b>muchinfo</b></sub><br><sub><em>oid_maps |aT[ airpost net</em></sub></td>
  <td align="center"><a href="compare/wps_screenshots/mysansa.png"><img src="compare/wps_screenshots/mysansa.png" width="200" alt="mysansa"></a><br><sub><b>mysansa</b></sub><br><sub><em>wex@supertel.fi</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/naranjada.png"><img src="compare/ref_screenshots/naranjada.png" width="200" alt="naranjada"></a><br><sub><b>naranjada</b></sub><br><sub><em>Simon Rothen</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/nerdSketch.png"><img src="compare/ref_screenshots/nerdSketch.png" width="200" alt="nerdSketch"></a><br><sub><b>nerdSketch</b></sub><br><sub><em>Humberto Santana</em></sub></td>
  <td align="center"><a href="compare/wps_screenshots/newClix-12-crashedMetal.png"><img src="compare/wps_screenshots/newClix-12-crashedMetal.png" width="200" alt="newClix-12-crashedMetal"></a><br><sub><b>newClix-12-crashedMetal</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/newClix-13-fireShine.png"><img src="compare/ref_screenshots/newClix-13-fireShine.png" width="200" alt="newClix-13-fireShine"></a><br><sub><b>newClix-13-fireShine</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/newClix-14-texturedSteel.png"><img src="compare/ref_screenshots/newClix-14-texturedSteel.png" width="200" alt="newClix-14-texturedSteel"></a><br><sub><b>newClix-14-texturedSteel</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/newClix-15-yellowMesh.png"><img src="compare/ref_screenshots/newClix-15-yellowMesh.png" width="200" alt="newClix-15-yellowMesh"></a><br><sub><b>newClix-15-yellowMesh</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/newClix-16-redSomething.png"><img src="compare/ref_screenshots/newClix-16-redSomething.png" width="200" alt="newClix-16-redSomething"></a><br><sub><b>newClix-16-redSomething</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/newClix-17-greenRings.png"><img src="compare/ref_screenshots/newClix-17-greenRings.png" width="200" alt="newClix-17-greenRings"></a><br><sub><b>newClix-17-greenRings</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/newClix-18-frozenGrey.png"><img src="compare/ref_screenshots/newClix-18-frozenGrey.png" width="200" alt="newClix-18-frozenGrey"></a><br><sub><b>newClix-18-frozenGrey</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/newClix-19-blueGlass.png"><img src="compare/ref_screenshots/newClix-19-blueGlass.png" width="200" alt="newClix-19-blueGlass"></a><br><sub><b>newClix-19-blueGlass</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/notgray.png"><img src="compare/ref_screenshots/notgray.png" width="200" alt="notgray"></a><br><sub><b>notgray</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/orange_glow_v2.png"><img src="compare/ref_screenshots/orange_glow_v2.png" width="200" alt="orange_glow_v2"></a><br><sub><b>orange_glow_v2</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/photoSkins-bass.png"><img src="compare/ref_screenshots/photoSkins-bass.png" width="200" alt="photoSkins-bass"></a><br><sub><b>photoSkins-bass</b></sub><br><sub><em>Humberto Santana</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/photoSkins-blue.png"><img src="compare/ref_screenshots/photoSkins-blue.png" width="200" alt="photoSkins-blue"></a><br><sub><b>photoSkins-blue</b></sub><br><sub><em>Humberto Santana</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/photoSkins-blue2.png"><img src="compare/ref_screenshots/photoSkins-blue2.png" width="200" alt="photoSkins-blue2"></a><br><sub><b>photoSkins-blue2</b></sub><br><sub><em>Humberto Santana</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/photoSkins-blue3.png"><img src="compare/ref_screenshots/photoSkins-blue3.png" width="200" alt="photoSkins-blue3"></a><br><sub><b>photoSkins-blue3</b></sub><br><sub><em>Humberto Santana</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/photoSkins-circuit.png"><img src="compare/ref_screenshots/photoSkins-circuit.png" width="200" alt="photoSkins-circuit"></a><br><sub><b>photoSkins-circuit</b></sub><br><sub><em>Humberto Santana</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/photoSkins-green.png"><img src="compare/ref_screenshots/photoSkins-green.png" width="200" alt="photoSkins-green"></a><br><sub><b>photoSkins-green</b></sub><br><sub><em>Humberto Santana</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/photoSkins-grey.png"><img src="compare/ref_screenshots/photoSkins-grey.png" width="200" alt="photoSkins-grey"></a><br><sub><b>photoSkins-grey</b></sub><br><sub><em>Humberto Santana</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/photoSkins-orange.png"><img src="compare/ref_screenshots/photoSkins-orange.png" width="200" alt="photoSkins-orange"></a><br><sub><b>photoSkins-orange</b></sub><br><sub><em>Humberto Santana</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/photoSkins-red.png"><img src="compare/ref_screenshots/photoSkins-red.png" width="200" alt="photoSkins-red"></a><br><sub><b>photoSkins-red</b></sub><br><sub><em>Humberto Santana</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/photoSkins-redVinyl.png"><img src="compare/ref_screenshots/photoSkins-redVinyl.png" width="200" alt="photoSkins-redVinyl"></a><br><sub><b>photoSkins-redVinyl</b></sub><br><sub><em>Humberto Santana</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/photoSkins-road.png"><img src="compare/ref_screenshots/photoSkins-road.png" width="200" alt="photoSkins-road"></a><br><sub><b>photoSkins-road</b></sub><br><sub><em>Humberto Santana</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/photoSkins-tiger.png"><img src="compare/ref_screenshots/photoSkins-tiger.png" width="200" alt="photoSkins-tiger"></a><br><sub><b>photoSkins-tiger</b></sub><br><sub><em>Humberto Santana</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/photoSkins-vinyl.png"><img src="compare/ref_screenshots/photoSkins-vinyl.png" width="200" alt="photoSkins-vinyl"></a><br><sub><b>photoSkins-vinyl</b></sub><br><sub><em>Humberto Santana</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/photoSkins-yellow.png"><img src="compare/ref_screenshots/photoSkins-yellow.png" width="200" alt="photoSkins-yellow"></a><br><sub><b>photoSkins-yellow</b></sub><br><sub><em>Humberto Santana</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/pink_petal.png"><img src="compare/ref_screenshots/pink_petal.png" width="200" alt="pink_petal"></a><br><sub><b>pink_petal</b></sub><br><sub><em>P Poorten</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/pixelsky.png"><img src="compare/ref_screenshots/pixelsky.png" width="200" alt="pixelsky"></a><br><sub><b>pixelsky</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/poppet.png"><img src="compare/ref_screenshots/poppet.png" width="200" alt="poppet"></a><br><sub><b>poppet</b></sub><br><sub><em>Phil Dennison</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/poppetaa.png"><img src="compare/ref_screenshots/poppetaa.png" width="200" alt="poppetaa"></a><br><sub><b>poppetaa</b></sub><br><sub><em>Phil Dennison</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/prepod.png"><img src="compare/ref_screenshots/prepod.png" width="200" alt="prepod"></a><br><sub><b>prepod</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/rayboradio_OB.png"><img src="compare/ref_screenshots/rayboradio_OB.png" width="200" alt="rayboradio_OB"></a><br><sub><b>rayboradio_OB</b></sub><br><sub><em>Humberto Santana</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/red_leaves.png"><img src="compare/ref_screenshots/red_leaves.png" width="200" alt="red_leaves"></a><br><sub><b>red_leaves</b></sub><br><sub><em>P Poorten</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/retroTape.png"><img src="compare/ref_screenshots/retroTape.png" width="200" alt="retroTape"></a><br><sub><b>retroTape</b></sub><br><sub><em>Humberto Santana</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/retroTapeFixed.png"><img src="compare/ref_screenshots/retroTapeFixed.png" width="200" alt="retroTapeFixed"></a><br><sub><b>retroTapeFixed</b></sub><br><sub><em>Humberto Santana</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/revel.png"><img src="compare/ref_screenshots/revel.png" width="200" alt="revel"></a><br><sub><b>revel</b></sub><br><sub><em>Phil Dennison</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/rockblack.png"><img src="compare/ref_screenshots/rockblack.png" width="200" alt="rockblack"></a><br><sub><b>rockblack</b></sub><br><sub><em>: k3ttc4r :: http://kettcar.</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/wps_screenshots/rockbox_d3.png"><img src="compare/wps_screenshots/rockbox_d3.png" width="200" alt="rockbox_d3"></a><br><sub><b>rockbox_d3</b></sub></td>
  <td align="center"><a href="compare/wps_screenshots/rockbox_d3G.png"><img src="compare/wps_screenshots/rockbox_d3G.png" width="200" alt="rockbox_d3G"></a><br><sub><b>rockbox_d3G</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/sILVERwABBIE.png"><img src="compare/ref_screenshots/sILVERwABBIE.png" width="200" alt="sILVERwABBIE"></a><br><sub><b>sILVERwABBIE</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/scenicpod.png"><img src="compare/ref_screenshots/scenicpod.png" width="200" alt="scenicpod"></a><br><sub><b>scenicpod</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/seek_n_destroy_modified.png"><img src="compare/ref_screenshots/seek_n_destroy_modified.png" width="200" alt="seek_n_destroy_modified"></a><br><sub><b>seek_n_destroy_modified</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/silverblue.png"><img src="compare/ref_screenshots/silverblue.png" width="200" alt="silverblue"></a><br><sub><b>silverblue</b></sub><br><sub><em>silverblue@ruben-online.ch</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/simplex.png"><img src="compare/ref_screenshots/simplex.png" width="200" alt="simplex"></a><br><sub><b>simplex</b></sub><br><sub><em>Gary Light</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/simply_green.png"><img src="compare/ref_screenshots/simply_green.png" width="200" alt="simply_green"></a><br><sub><b>simply_green</b></sub><br><sub><em>Brandon Barrington</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/slick_bushfire.png"><img src="compare/ref_screenshots/slick_bushfire.png" width="200" alt="slick_bushfire"></a><br><sub><b>slick_bushfire</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/slick_letitblue.png"><img src="compare/ref_screenshots/slick_letitblue.png" width="200" alt="slick_letitblue"></a><br><sub><b>slick_letitblue</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/smart.png"><img src="compare/ref_screenshots/smart.png" width="200" alt="smart"></a><br><sub><b>smart</b></sub><br><sub><em>Sorin Costache</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/smartie2.png"><img src="compare/ref_screenshots/smartie2.png" width="200" alt="smartie2"></a><br><sub><b>smartie2</b></sub><br><sub><em>Sorin Costache</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/smooth.png"><img src="compare/ref_screenshots/smooth.png" width="200" alt="smooth"></a><br><sub><b>smooth</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/smooth2.png"><img src="compare/ref_screenshots/smooth2.png" width="200" alt="smooth2"></a><br><sub><b>smooth2</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/snespod.png"><img src="compare/ref_screenshots/snespod.png" width="200" alt="snespod"></a><br><sub><b>snespod</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/sport_x3.png"><img src="compare/ref_screenshots/sport_x3.png" width="200" alt="sport_x3"></a><br><sub><b>sport_x3</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/styleblue.png"><img src="compare/ref_screenshots/styleblue.png" width="200" alt="styleblue"></a><br><sub><b>styleblue</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/tapedeck.png"><img src="compare/ref_screenshots/tapedeck.png" width="200" alt="tapedeck"></a><br><sub><b>tapedeck</b></sub><br><sub><em>Krzysztof Czarnecki - krzych</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/teppop.png"><img src="compare/ref_screenshots/teppop.png" width="200" alt="teppop"></a><br><sub><b>teppop</b></sub><br><sub><em>Phil Dennison</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/teppopaa.png"><img src="compare/ref_screenshots/teppopaa.png" width="200" alt="teppopaa"></a><br><sub><b>teppopaa</b></sub><br><sub><em>Phil Dennison</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/the-letter.png"><img src="compare/ref_screenshots/the-letter.png" width="200" alt="the-letter"></a><br><sub><b>the-letter</b></sub><br><sub><em>https://github.com/Mandy-cyb</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/themify.png"><img src="compare/ref_screenshots/themify.png" width="200" alt="themify"></a><br><sub><b>themify</b></sub></td>
  <td align="center"><a href="compare/wps_screenshots/white ice 2.png"><img src="compare/wps_screenshots/white ice 2.png" width="200" alt="white ice 2"></a><br><sub><b>white ice 2</b></sub><br><sub><em>lukslince@hotmail.com</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/whiteyv2.png"><img src="compare/ref_screenshots/whiteyv2.png" width="200" alt="whiteyv2"></a><br><sub><b>whiteyv2</b></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/win95.png"><img src="compare/ref_screenshots/win95.png" width="200" alt="win95"></a><br><sub><b>win95</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/win95_wide.png"><img src="compare/ref_screenshots/win95_wide.png" width="200" alt="win95_wide"></a><br><sub><b>win95_wide</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/wmp11.png"><img src="compare/ref_screenshots/wmp11.png" width="200" alt="wmp11"></a><br><sub><b>wmp11</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/x8-2.png"><img src="compare/ref_screenshots/x8-2.png" width="200" alt="x8-2"></a><br><sub><b>x8-2</b></sub><br><sub><em>SockBox & P Poorten</em></sub></td>
</tr>
<tr>
  <td align="center"><a href="compare/ref_screenshots/xhibition.png"><img src="compare/ref_screenshots/xhibition.png" width="200" alt="xhibition"></a><br><sub><b>xhibition</b></sub><br><sub><em>Justin Fite - jdotfite@gmail</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/xplorr.png"><img src="compare/ref_screenshots/xplorr.png" width="200" alt="xplorr"></a><br><sub><b>xplorr</b></sub></td>
  <td align="center"><a href="compare/ref_screenshots/yellow_maple.png"><img src="compare/ref_screenshots/yellow_maple.png" width="200" alt="yellow_maple"></a><br><sub><b>yellow_maple</b></sub><br><sub><em>P Poorten</em></sub></td>
  <td align="center"><a href="compare/ref_screenshots/yellow_rose.png"><img src="compare/ref_screenshots/yellow_rose.png" width="200" alt="yellow_rose"></a><br><sub><b>yellow_rose</b></sub><br><sub><em>P Poorten</em></sub></td>
</tr>
</table>

---

*Converted with [Rockbox Theme Rescaler](rb_theme_converter_api.py) · Screenshots from iPod 6G reference captures, with Shanling Y1 simulator fallback*

