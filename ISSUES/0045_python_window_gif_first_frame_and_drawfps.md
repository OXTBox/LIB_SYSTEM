# 0045: Python window shows only the first frame of an animated GIF; hidden runs draw the real FPS

**Status**: fixed 22 Dec (xtalk_py)

**What we saw** (2 Dec 2026, building LIB_GIF, tube f1-01)
1. Stack images in the Python window (`xtalk_py/xtalk/stack/view.py`, `texture`) load a GIF named by `fileName`
   (or stored in the harvest) with raylib's `load_texture`: only the first frame. `frameCount`, `currentFrame`,
   `repeatCount`, `palindromeFrames` are known names (type_defaults.json) but do nothing. Found by reading the
   code, not by a run.
2. `tools/run_example_xt.py` makes `xt3d_GetFPS` answer 60 (game time), but `xt3d_DrawFPS` is raylib's own and
   draws the machine's real speed: the one GIF of `shapes_bouncing_ball` that differed between two runs.

**Cause**: 1 never built. 2 DrawFPS reads raylib's own counter, not our patched GetFPS.

**Fix / workaround**: 2 worked around in LIB_GIF/python/gif_log.py (draws "60 FPS" in raylib's LIME); the same
could go into run_example_xt so every hidden run agrees. 1: an animated texture per image (raylib LoadImageAnim
+ UpdateTexture a frame at a time, the GIF's own delays), honouring the four properties.

**Discoveries**: the xTalk dictionary facts are in LIB_GIF/ABOUT.md ("Showing").

**Log**
- 2 Dec 2026: opened (Opus).
- 22 Dec 2026 (tg-07): 1: GIFs by fileName or put into an image have played since 20 Dec (tube s1-19); now tested with a drawn picture (tests/test_look.py). palindromeFrames still does nothing (no script of ours uses it). 2: tools/run_example_xt.py draws "60 FPS", as LIB_GIF does.
