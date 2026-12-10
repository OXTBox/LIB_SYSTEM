# 0054: two traps met building the neon glow reveal (f1-06)

Opened 9 Dec 2026 (Opus). Status: fixed (branches `neon-reveal`).

1. **xTalk: `empty = 0` is true.** The XT stand-in kept its last step in a local that starts empty; `if tStep is
   sNeonStep then exit` left at once on step 0 (0 = empty), so the glow never switched off at a reveal's start.
   Caught by t84 ("steps 0 1 2 3 4"). Fix: `if sNeonStep is not empty and tStep = sNeonStep`. Rule: test empty first
   whenever a local may be empty and is compared with a number.
2. **raylib's DLL and `\\wsl$` paths.** The bench, opened from the WSL tree on Windows, finds the shader files with
   LiveCode (`there is a file` is true), but the raylib DLL may not read a `//wsl$/...` path: the shaders would not
   load and, with no message, the glow would be quietly off. The raylib examples already copy such files into the
   temporary folder (xtExResource). Fix: `xbNeonFile` does the same; a line in the bench log when the shaders are
   found but don't load. Not yet seen in the real bench (Python engine only so far).
