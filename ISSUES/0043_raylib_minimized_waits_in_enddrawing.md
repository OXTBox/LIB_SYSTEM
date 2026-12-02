# 0043: a minimized raylib window stops the frame inside EndDrawing (would hold LiveCode)

**Status:** worked around in core / core_window_flags (branch `hardware-examples` of xt3D_Raylib_Livecode_Bridge)

**What we read:** raylib's desktop PollInputEvents (called by EndDrawing) calls `glfwWaitEvents()` instead of
`glfwPollEvents()` while the window is minimized and FLAG_WINDOW_ALWAYS_RUN is off (also when EnableEventWaiting is on).
The frame then waits for the next window event. In LiveCode the frame runs on LiveCode's own thread, so the IDE
would wait with it. raylib's own core_window_flags example presses N to minimize for 3 seconds: with no events coming
the 3 seconds never pass.

**Workaround:** our core_window_flags turns "always run" on for the minimized time and off again after (said in its
header). Any game that minimizes its raylib window, or calls xt3d_EnableEventWaiting, should do the same.
Seen in the source (raylib 6.5-dev `rcore_desktop_glfw.c`, PollInputEvents); not yet seen on his machine.

**Also met in the same round:** raylib's Windows build (GLFW) never sets the touch point count
(GetTouchPointCount is always 0 there; only the web, Android, DRM and SDL builds count touches). core_input_multitouch
gives ball 0 to the held mouse instead (said in its header).

**Log:**
- 2 Dec 2026: found while building the 11 hardware examples (x1-16).
