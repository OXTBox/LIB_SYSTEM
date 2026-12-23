# 0090: raylib examples in the Python window: the hidden pointer is still shown

- **Status:** fix built 22 Dec 2026 (xtalk_py branch examples-review), NOT yet seen working: waits for the owner's look
- **Found:** 22 Dec 2026, the owner, session 1: core / core_input_mouse, "cursor didn't hide when H key pressed"

**Checked:** the key reaches the script and raylib's IsCursorHidden turns true and false with H. So it is lost after raylib.
**Cause, likely:** raylib (GLFW) hides the pointer by a see-through picture; a Linux window under Windows (WSLg) may show an arrow all the
same (microsoft/wslg issue 376 reports hiding trouble too).
**Fix:** `xtalk/xt3d/mouse.py`, Pointer: also the X server's own "no pointer" (XFixesHideCursor), only while the pointer is over our window.
**If it still shows:** a small trial window with several ways to hide, one key each, for him to compare. Our own stack window (View) hides by raylib's
way too: give it the same once this is seen to work.
