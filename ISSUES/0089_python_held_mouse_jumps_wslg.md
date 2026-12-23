# 0089: raylib examples in the Python window: the held mouse makes the camera jump and spin

- **Status:** fixed 22 Dec 2026 (xtalk_py branch examples-review), the owner played all three: ok (22 Dec 22:04)
- **Found:** 22 Dec 2026, the owner, session 1: core_3d_camera_first_person, _fps, _free: "the offsets are CRAZY and the camera cant be controlled";
  "start position was far offset from cube at center"

**Cause 1, measured:** raylib's DisableCursor puts the mouse in the middle of the window, and the first frame reads that as a movement of 400,225
pixels. UpdateCamera turned the view 50 to 74 degrees before the mouse was used (first person: facing a wall, which looked orthographic).
This is raylib's own code (6.2), seen on real Windows too (Windows Python, 50 degrees), so the xRay window in LiveCode very likely does it: not checked.

**Cause 2, likely, not measured:** after that raylib relies on putting the real pointer back in the middle, or on raw movements. A Linux window under Windows
(WSLg) does not play along (as seen in 0026).

**Why the tests missed it:** the hidden check replaced DisableCursor by nothing and moved no real mouse. "0 script errors" says nothing about control.

**Fix:** `xtalk/xt3d/mouse.py`: the pointer is only hidden, the way it really went is counted, raylib gets that as its own mouse position. The middle is
still asked for near the edge; where Windows refuses, holding the pointer at the edge keeps turning. XTALK_HARD_GRAB=1 = raylib's own way.

**Tests:** `tests/test_mouse.py` (a fake hand sends mouse events to a hidden window; the middle allowed and refused); every play check now moves that hand
and `tools/review_examples.py` flags any jump.
