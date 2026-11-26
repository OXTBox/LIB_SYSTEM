# 0027 xtalk_py: `set the randomSeed` did nothing (25 Nov 2026, night)

**Status:** fixed (xtalk_py branch `native-bench`, not merged)

**What we saw:** building the repeatable bench (HANDOFF_NATIVE step 0), two uDead runs never matched. Besides the
game's `set the randomSeed to the milliseconds`, the Python runtime simply stored the randomSeed and never
seeded random(): even uDead's fixed per-level seed (`20090 + pIndex * 7919`) gave different maps every run.

**Cause:** `set_global_prop` kept the value in its property table only.

**Fix:** measured in LiveCode first: the seed is rounded (12345.7 -> 12346) and reads back as set, also after
random() calls. Ours now does the same and seeds Python's `random`. Same seed = same numbers every run, but
not LiveCode's numbers (another generator).

**Discoveries:** `the milliseconds` / `the seconds` / `the ticks` can now be given a test clock
(`xtalk.interp.CLOCK[0]`); `tools/bench_xt3d.py` uses one, so uDead's "work until 7 ms went by" loop
(uDead.FieldWork) does the same work every run. Two processes, 300 frames: the same state byte for byte.

**Log**
- 25 Nov 2026 night: found, measured, fixed (Opus).
