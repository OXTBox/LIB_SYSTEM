# 0086: four small gaps in the Python window, found while measuring for tg-07

**Status**: 1, 2, 3 fixed 23 Dec (xtalk_py own-apps-python); 4, 5, 6 open

**What we saw** (22 Dec 2026)
1. A polygon's, curve's or line's rect grows with its line in the real engines (points 200..600: lineSize 1 gives 199,199,601,601;
   4 gives 197,197,603,603). In Python it is always 200,200,601,601. A script that reads the rect or width is off by a few pixels.
2. `group button "X"` / `group field "A" and field "B"`: "can't find handler group". Not built.
3. Comfy Games' rating stars draw as "?": the letters made for the window do not hold the star sign, and Arial has none (Windows
   takes it from another font).
4. tools/native_sigs.py says xbDrawGame "changed": the test bench script's handler was changed after its fast Python version was
   written (seen before tg-07 too), so the slower translated one runs. Right pictures, only slower.

**Cause**: 1, 2 never built. 3: view.py CODEPOINTS, and no second font to turn to.

**Fix / workaround**: none yet. 4: check the fast version against the xTalk, then put the new signature in SIGS
(xtalk_py/xtalk/native/xt3d_testbench_host.py). 3 belongs to tg-09 (our own apps in the Python window).

**Log**
- 22 Dec 2026: opened (Opus).
- 23 Dec 2026 (tg-09): 1 fixed (half the lineSize and one more, measured for 0 to 16; arrows not done), 2 built (`group`, `ungroup`), 3 fixed (signs the usual
  letters lack come from Segoe UI Symbol). 4 stays open.
- 24 Dec 2026 (em-01): 5. a line with markers: in the real engines the rect is the markers' reach round the points, plus markerLineSize div 2 + 1; in
  Python only the line counts. Open, small (nothing is drawn wrong).
  6. `select after char 3 of field` in a stack that is not shown: the real engines then answer `the selectedChunk`, Python says empty. Open, small.
