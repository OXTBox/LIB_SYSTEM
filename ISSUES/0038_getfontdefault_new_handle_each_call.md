# 0038: xt3d_GetFontDefault() makes a new handle at every call

**Status:** fixed 22 Dec 2026 (bridge + xtalk_py); in the owner's DLL of 22 Dec 16:39; not in the 0.1.0 download

**What we saw:** two raylib examples (text_words_alignment, core_text_file_loading) call `xt3d_GetFontDefault()` inside
their frame loop. Each call goes through the generated wrapper, which stores the returned Font in a new handle
(`xt_new_Font`), so the Font table grows by one slot every frame (the font itself is raylib's and is not copied on the
graphics card: only the handle table grows). Unloading such a handle would unload raylib's default font.

**Cause:** the generator wraps every `Font`-returning function the same way (`return xt_new_Font(...)`).

**Fix / workaround:** take it once in setup and keep it (the round-1 examples do). A real fix: a helper that answers the
same handle for the default font every time, and an `UnloadFont` that ignores it (a bridge change: his rebuild).

**Log:**
- 30 Nov 2026: noticed while writing text_animations (x1-16 round 1); not fixed.
- 22 Dec 2026 (tg-04): one handle for the default font (shim `xt_live_Font`): read again at every use, so it survives CloseWindow and a new window; UnloadFont leaves it alone. `xt3d.lcb` unchanged. `tests/lcrun/run.sh`: 501 handles with the 2 Dec DLL, 1 with the test build. The two examples need no change.
- 22 Dec 2026, 16:39: he rebuilt; `tests/lcrun/run.sh` passes with his DLL.
