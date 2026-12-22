# 0074 After Hunter's Game Player stack is deleted, shell() gives nothing (OXT-Beyond, headless) (open)

Seen 22 Dec 2026 in OXT-BEYOND/tests/t48_lib_input.txt (OXT-Beyond engine only; LiveCode 9.6.3 server passes all 114 checks).
Hunter now plays in the Game Player on the project's engine (xt3D_Raylib_Livecode_Bridge/testbench/vibe_engine_xt3d.livecodescript).
After `delete stack "Play Hunter"` every `shell()` gives empty and runs nothing, so the test's last check
("throwaway folder removed", `rm -rf`) fails and the folder stays in /tmp.

What we know:
- shell works right up to the delete, and fails right after it; the shellCommand stays /bin/sh, sysError 0.
- It is not a handler in the Game Player or Hunter scripts: emptied both scripts before the delete, the same.
- Calling the Game Player's closeStack steps one by one (Player.LoadingEnd, ScreensDown, OverlayDown, UseMe,
  Game.Exit, Audio.StopMusic) leaves shell working.
- The card has 61 controls, 52 of them players (the engine's sounds). A small stack with 52 players (two started)
  deleted the same way does NOT break shell, so the cause is not found yet.
- Libraries in use then: LIB_CONFIG, LIB_SCREENS, LIB_LOADING, LIB_INPUT, LIB_MCP, VibeEngineXt3d, lib_theme, lib_gui, LIB_DATA.

Not worked round in the test (the check stays as it is). A way round, if wanted: remove the throwaway folder without
shell, or before Hunter runs. Where to look next: what deleting a stack with the engine's sound players does in
OXT-Beyond's Linux engine (child processes / SIGCHLD?), and LIB_MCP's sockets.
