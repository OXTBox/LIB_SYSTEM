# 0091 raylib-xtalk: the camera swings away when an example starts

**Status:** fix built, 0.2.1 (branch mouse-start-jump), waits for the owner's play in LiveCode. In 0.1.0 and 0.2.0 (GitHub, itch.io).
**Seen:** owner, 22 Dec 2026, LiveCode: core_3d_camera_first_person, models_basic_voxel, models_first_person_maze, shaders_depth_rendering,
shaders_model_shader, shaders_raymarching_rendering, shaders_simple_mask, shaders_texture_tiling, textures_portal_window,
audio_sound_positioning: the view turns, towards the mouse (on the stack's button, outside the raylib window).

**Cause, two parts:**
1. raylib's DisableCursor / EnableCursor put raylib's mouse in the middle; that frame's GetMouseDelta counts it as a movement (0089).
2. The IDE has the focus, not the raylib window: raylib believes in the middle, GLFW still has the real pointer. The first mouse report
   carries the whole way between them. Same for a new window (raylib counts from 0,0).

**Fix:** xt3d_shim.c, "the mouse taken hold of": no movement in the frame of the call, none in the frame of the first report after it.
Covers UpdateCamera and GetMouseDelta, so all scripts. No script or handler changed. Same in the Python engine (xtalk/xt3d/mouse.py).
**Test:** `tests/mouse_start_dll.py DLL` by Windows Python, hidden: 5 checks fail with the 0.2.0 DLL, none with 0.2.1.
**Not tested by it:** the first report after DisableCursor itself (Windows gives a hidden window without focus none): only play shows it.
