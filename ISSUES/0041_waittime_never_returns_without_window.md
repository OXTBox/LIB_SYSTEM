# 0041: raylib's WaitTime never returns when no window is open

**Status:** fixed 22 Dec 2026 (bridge + xtalk_py); in the owner's DLL of 22 Dec 16:39; not in the 0.1.0 download

**What we saw:** the round-11 lc-run test of the xt3d .lcb (no IDE) stopped forever at `xt3d_WaitTime(0.4)` after
`xt3d_InitAudioDevice` with no window.

**Cause (likely):** raylib's WaitTime waits on GetTime(), which reads the window library's clock; before InitWindow that
clock answers 0, so the wait never ends.

**Workaround:** the test opens a hidden window first (`xt3d_InitHidden`). A script that calls `xt3d_WaitTime` before
`xt3d_InitWindow` would freeze LiveCode the same way. A guard in the shim (WaitTime does nothing with no window) is a
one-line change for a later round, on his word.

**Log:**
- 2 Dec 2026: found during x1-16 round 11's lc-run test.
- 22 Dec 2026 (tg-04): WaitTime is guarded like the other calls: with no window it returns at once. The test hangs with the 2 Dec DLL and passes with the test build, before a window and after CloseWindow.
- 22 Dec 2026, 16:39: he rebuilt; `tests/lcrun/run.sh` passes with his DLL.
