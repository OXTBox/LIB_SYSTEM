# 0113: "Make a new one" fails in a program built with OXT-Beyond

**Status**: fixed on branch (LIB_COMFY `installer-tools`), not merged

**What we saw** (28 Dec 2026): Comfy Games, "Make a new one": "The filename, directory name, or volume label syntax is incorrect."

**Cause**: `shell()` on Windows goes through `cmd.exe /C`, which drops the first and last quote of a line that begins with a quote.
LiveCode hands the line over as it is, so we put a second pair of quotes around it. OXT-Beyond's shell adds that pair itself; ours was then one too many.

**Fix**: the line begins with `@` and has no second pair. Tried: OXT-Beyond's shell in a real program, and cmd.exe with the line exactly as LiveCode
hands it over. Not tried inside LiveCode for Windows itself.

**Where else**: "Open in ComfyUI" in the same script had it too (fixed the same way, not tried with ComfyUI running). The public zip Vibecode3D 0.9.1
is built with the same engine and has the old script, so it should fail there as well (not started to check).

**Rule**: a command for shell() that begins with a quoted program gets `@` in front, never extra quotes around it.

**Log**
- 28 Dec 2026: found while trying the tools from the installed Library, fixed (Opus).
