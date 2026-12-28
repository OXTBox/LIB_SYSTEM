# 0115: AI port: /eval refuses an expression with a line end after it

**Status**: open (small)

**What we saw** (28 Dec 2026, Library of Setup 0.9.3, OXT-Beyond's engine): `/eval` with `VL.MineFolder()` and a line end gives "ERROR: 618,...";
without the line end it works. The same with `1+1`. `/run` takes both. An AI that sends a file (curl --data-binary) falls into this.

**Cause**: `value()` gets the text as it came. Only seen on the way through the Library's own `DevServer.Eval` (`return value(pCode)`).

**Fix, not made**: `value(word 1 to -1 of pCode)` in `LIB_PUBLIC/launcher/vibe_launcher.livecodescript` and in `LIB_MCP/livecode/lib_mcp.livecodescript`,
or a line in `FOR_AI.md`. The launcher's stack must be saved again with it, and the program built again.
