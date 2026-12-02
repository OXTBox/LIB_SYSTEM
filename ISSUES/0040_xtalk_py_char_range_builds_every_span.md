# 0040: xtalk_py: `char a to b` (and `byte a to b`) of a long text built a list of every character

**Status:** fixed (xtalk_py branch bridge-calls-11)

**What we saw:** x1-16 round 11's audio_spectrum_visualizer hung in the Python engine (5 minutes for 3 frames). Each
refill cuts 4096 bytes out of an 8 MB wave (`byte tFrom to tTo of sData`).

**Cause:** `chunks.get` had a shortcut for `char n` only; `char a to b` asked `spans()` for a list of every character
(8 million pairs, every call; texts that long are not cached for chars).

**Fix:** `char a to b` is a slice in `xtalk/chunks.py` (same 1-based / negative rules through `_range`). The example
now runs at 8 ms a frame; interp 465, transpile 935, stack 203, native 6003 still pass.

**Log:**
- 2 Dec 2026: found and fixed while building round 11.
