# 0111: the first test after a cold start of the LIB_MCP standalone comes back blank, and says it is fine

**Status**: fixed (branch cold-start-stdin, LIB_MCP; not merged)

**What we saw** (27 Dec 2026): `LIB_CITY/tests/editor_headless.sh`, the first test after the restart, printed nothing and ended with exit code 0. The second run was right.
Repeated with a one-line script: blank on a cold start, right on the next two calls.

**Cause**: `lcmcp run -` read its code from stdin only after starting the standalone. The Windows programs called on the way (`tasklist.exe`, `taskkill.exe`) had
swallowed the waiting text by then, so LiveCode ran an empty script. Code given as an argument was never affected.

**Fix**: the code is read first; the Windows programs get no stdin; empty code is refused ("no code was given, nothing ran", exit code 2).
Checked: cold start 3 of 3 right, the LIB_CITY test right from cold, LIB_MCP's own tests 10 of 10.

**Discoveries**: `run_all_tests` counted "no output at all" as a failure only for its `lc` group. A blank LIB_MCP or Python test would have passed there too;
the runner now fails those as well.

**Log**
- 27 Dec 2026: opened and fixed (Opus).
