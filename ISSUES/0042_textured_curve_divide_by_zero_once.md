# 0042: textures_textured_curve: a divide by zero seen once in a hidden run

**Status:** fixed 22 Dec 2026 (bridge branch xray-tickets, examples only)

**What we saw:** `xtalk_py/tools/run_example_xt.py --all` (2 Dec) listed textures_textured_curve with
"expression: divide by zero". Run alone (61 frames, 3 frames, three times; on the round-11 branch and on main) it has
no error.

**Cause (likely):** the part divides by a segment length (`-dy / tLen`, `dx / tLen`): two curve points in the same place
give 0. Depends on where the hidden mouse sits; not round 11's work.

**Fix (when wanted):** skip a segment whose length is 0, as raylib's C would just give inf/NaN there without stopping.

**Log:**
- 2 Dec 2026: seen once in the --all run of round 11.
- 22 Dec 2026 (tg-04): reproduced: the cause above was wrong (zero-length segments were always skipped). With road.png missing the picture's height is 0 and `tLen / (sRoadH * 2)` stops with exactly this error. Why the picture did not load that one time in the --all run is not known. Now at least 1. All 227 examples were then run without raylib's pictures: billboard_rendering, decals, textured_cube and unicode_ranges stopped too (fixed); image_text crashed (0084).
