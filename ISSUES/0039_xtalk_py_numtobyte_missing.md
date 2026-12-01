# 0039: xtalk_py had no numToByte / byteToNum

**Status:** fixed (xtalk_py branch bridge-calls-5)

**What we saw:** x1-16 round 5 passes pixels as binary strings (one char a byte). The Python engine had `numToChar` and
`charToNum` but not `numToByte` / `byteToNum`, so a script building bytes would stop with an unknown function.

**Cause:** never needed before; `byte` chunks already worked (the parser reads `byte` as `char`).

**Fix:** `f_numtobyte` (chr of the number mod 256) and `f_bytetonum` in `xtalk/interp.py`. `tools/xtpy diff` on a string
with bytes 65, 0, 200 and numToByte(321): interpreter, translated, fast mode and LiveCode 9.6.3 all answer `3,200,0,true`.
Not yet in tests/expr_cases.txt (its golden answers come from the Windows LiveCode standalone: add at the next golden run).

**Log:**
- 30 Nov 2026: found and fixed while writing round 5's examples.
