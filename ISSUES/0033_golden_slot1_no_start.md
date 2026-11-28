# 0033 xtalk_py: tools/golden.py could not start its second LiveCode copy (28 Nov 2026)

**Status:** open, not looked into

**What we saw:** `python3 -I tools/golden.py` (twice, the second time with LIBMCP_WAIT=90) stopped with
`lib_mcp.client.NotRunning: Started .../LIB_MCP/standalone/xt3d_MCP_1.exe but no token file appeared in 90s.`
Slot 0 (xt3d_MCP.exe) answered every `lcmcp --standalone` call that day. No xt3d_MCP_1.exe was left running
(tasklist). The 8 new golden cases of 28 Nov were put into tests/golden.json by hand from slot-0 runs.

**Next:** start slot 1 by hand (`lcmcp --standalone --slot 1 ...` or the client) and see whether it starts at all
(the windowless standalone takes ~10 s per shell call); if it is broken, rebuild that copy or let golden.py use
slot 0 only.

**Log**
- 28 Nov 2026: logged (Opus).
