# 0087: the "hidden" play check of a raylib example showed its window

- **Status:** fixed 22 Dec 2026 (xtalk_py branch examples-review)
- **Found:** 22 Dec 2026, Claude (tg-08)

`tools/run_example_xt.py NAME --play` with `XTALK_PLAY_TEST=N` opened the window hidden, but every example calls
`xt3d_ClearWindowState 128` (un-hide) right after InitWindow. Only the other runner, run(), took that flag out. So the check showed
the window for its frames (about 7 windows, 1 to 4 seconds each, on 22 Dec around 21:00).

**Fix:** in the check, the hidden flag is taken out of ClearWindowState / SetWindowState, and maximize, minimize, restore, fullscreen, focus and the
cursor grab do nothing. Measured: raylib's IsWindowHidden is true on every frame (core_basic_window, 31 of 31).
