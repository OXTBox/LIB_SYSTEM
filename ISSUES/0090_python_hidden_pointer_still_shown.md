# 0090: raylib examples in the Python window: the hidden pointer is still shown

- **Status:** worked around 22 Dec 2026: the sessions play by Windows' own Python. The first fix (XFixesHideCursor) did NOT help and is taken out again: the owner, 22 Dec 22:13, "it still doesn't want to hide the cursor"
- **Found:** 22 Dec 2026, the owner, session 1: core / core_input_mouse, "cursor didn't hide when H key pressed"

**Checked:** the key reaches the script and raylib's IsCursorHidden turns true and false with H. So it is lost after raylib.
**Cause, likely:** raylib (GLFW) hides the pointer by a see-through picture; a Linux window under Windows (WSLg) may show an arrow all the
same (microsoft/wslg issue 376 reports hiding trouble too).
**First fix, taken out:** also the X server's own "no pointer" (XFixesHideCursor), only while the pointer is over our window.
**The owner's test (his idea):** the same scripts on V:, run by Windows' own Python, no Linux window:
`V:\APPS\Raylib_Examples_Python_Windows\Play core_input_mouse.cmd` (made by xtalk_py/tools/windows_copy.py). Hidden run there: no errors, raylib says
hidden with H, NVIDIA's own Windows driver. 
**The owner, 22 Dec: "it hides on V:"**: the fault is the Linux window's (WSLg), not our scripts' or raylib's. Still so in any Linux window of ours.
**Now:** all 227 examples are in that folder and play from there. Checked hidden on Windows: 227 of 227, no errors, no missing files.
