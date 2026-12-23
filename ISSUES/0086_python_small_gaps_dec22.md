# 0086: three small gaps in the Python window, found while measuring for tg-07

**Status**: open

**What we saw** (22 Dec 2026)
1. A polygon's, curve's or line's rect grows with its line in the real engines (points 200..600: lineSize 1 gives 199,199,601,601;
   4 gives 197,197,603,603). In Python it is always 200,200,601,601. A script that reads the rect or width is off by a few pixels.
2. `group button "X"` / `group field "A" and field "B"`: "can't find handler group". Not built.
3. Comfy Games' rating stars draw as "?": the letters made for the window do not hold the star sign, and Arial has none (Windows
   takes it from another font).

**Cause**: 1, 2 never built. 3: view.py CODEPOINTS, and no second font to turn to.

**Fix / workaround**: none yet. 3 belongs to tg-09 (our own apps in the Python window).

**Log**
- 22 Dec 2026: opened (Opus).
