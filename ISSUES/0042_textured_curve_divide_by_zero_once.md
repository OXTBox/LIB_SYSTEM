# 0042: textures_textured_curve: a divide by zero seen once in a hidden run

**Status:** open (not reproduced)

**What we saw:** `xtalk_py/tools/run_example_xt.py --all` (2 Dec) listed textures_textured_curve with
"expression: divide by zero". Run alone (61 frames, 3 frames, three times; on the round-11 branch and on main) it has
no error.

**Cause (likely):** the part divides by a segment length (`-dy / tLen`, `dx / tLen`): two curve points in the same place
give 0. Depends on where the hidden mouse sits; not round 11's work.

**Fix (when wanted):** skip a segment whose length is 0, as raylib's C would just give inf/NaN there without stopping.

**Log:**
- 2 Dec 2026: seen once in the --all run of round 11.
