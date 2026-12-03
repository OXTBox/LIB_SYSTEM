# 0047: a hidden Python window that changes size draws nothing afterwards

**Status**: worked around in LIB_GIF (gif_log.py remakes the hidden window at the stack's size); open in xtalk_py (x1-20)

**What we saw** (3 Dec 2026, LIB_GIF f1-08)
- Face Studio and the energy editor are script-only stacks that `set the rect of me` in preOpenStack (256 x 256 ->
  1200 x 720). In a hidden View (`View(rt, hidden=True)`), after `follow_stack_size` calls `rl.set_window_size`,
  nothing drawn reaches the picture: a line drawn by hand gives 0 lit pixels (468 before the resize). A raylib
  viewport + projection reset does not help: the hidden window's surface seems to keep its first size.
- Every hidden run of a stack that sizes itself is affected (xtpy snaps, surveys, recordings): black pictures.

**Cause**: not proven. GLFW hidden window + set_window_size under WSLg; the default framebuffer seems not to follow.

**Fix / workaround**: gif_log.py `remake_if_resized()`: after open (and after settling) a stack whose size differs
from the window gets a new hidden View at its size (`View.close()` ends the raylib window). The same could go into
xtalk_py (View: re-create the hidden window when the stack's size changes, or open the window after preOpenStack).

**Log**
- 3 Dec 2026: opened (Opus).
