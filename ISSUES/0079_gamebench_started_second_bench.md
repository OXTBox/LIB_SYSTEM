# 0079: tools/gamebench started a second games bench while one was busy

**Status:** fixed (bridge branch xray-bench-all, 22 Dec 2026; not merged). Related: 0003.

**What we saw:** after one call got no answer, three xt3d_Bench_LibMCP.exe ran (windows on the owner's screen); the first
one was idle and could no longer be reached.

**Cause:** gamebench treats "ping fails" as "not running": it deleted the token file and started a new copy. A bench busy
for a while (or with a dialog up) fails the ping too.

**Fix:** gamebench looks for a running xt3d_Bench_LibMCP.exe first and refuses (exit 3) to start another;
tools/xray_games_window.py reads exit 3 as no answer.

**Log:**
- 22 Dec 2026: tg-03; the two extra copies (started by Claude) were closed.
