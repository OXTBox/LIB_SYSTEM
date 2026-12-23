# 0090: raylib examples in the Python window: the hidden pointer is still shown

- **Status:** open. The first fix (XFixesHideCursor) did NOT help: the owner, 22 Dec 22:13, "it still doesn't want to hide the cursor"
- **Found:** 22 Dec 2026, the owner, session 1: core / core_input_mouse, "cursor didn't hide when H key pressed"

**Checked:** the key reaches the script and raylib's IsCursorHidden turns true and false with H. So it is lost after raylib.
**Cause, likely:** raylib (GLFW) hides the pointer by a see-through picture; a Linux window under Windows (WSLg) may show an arrow all the
same (microsoft/wslg issue 376 reports hiding trouble too).
**Fix:** `xtalk/xt3d/mouse.py`, Pointer: also the X server's own "no pointer" (XFixesHideCursor), only while the pointer is over our window.
**The owner's test (his idea):** the same scripts on V:, run by Windows' own Python, no Linux window:
`V:\APPS\Raylib_Examples_Python_Windows\Play core_input_mouse.cmd` (made by xtalk_py/tools/windows_copy.py). Hidden run there: no errors, raylib says
hidden with H, NVIDIA's own Windows driver. Waits for his look.
- Hides on V:: the fault is the Linux window's (WSLg). Then: play the examples by Windows Python instead, and take the XFixes part out again.
- Still shows on V: too: the fault is ours or raylib's; look again.
