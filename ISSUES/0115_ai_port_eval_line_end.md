# 0115: AI port: /eval refuses an expression with a line end after it

**Status**: fixed (LIB_MCP, 28 Dec 2026)

**What we saw** (28 Dec 2026, Library of Setup 0.9.3, OXT-Beyond's engine): `/eval` with `VL.MineFolder()` and a line end gives "ERROR: 618,...";
without the line end it works. The same with `1+1`. `/run` takes both. An AI that sends a file (curl --data-binary) falls into this.

**Cause**: `value()` gets the text as it came. Only seen on the way through the Library's own `DevServer.Eval` (`return value(pCode)`).

**Fix**: `DevServer.Handle` in `LIB_MCP/livecode/lib_mcp.livecodescript` takes the white space off both ends before `/eval` hands it on, so every program
with the port has it. Tried in an installed copy, with LF and CR LF.
