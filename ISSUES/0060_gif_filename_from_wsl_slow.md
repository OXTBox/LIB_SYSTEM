# 0060: "set the filename" of a GIF from \\wsl$ takes seconds in OXT-Beyond on Windows

**Status**: worked round in LIB_SCREENS (14 Dec 2026, branch menu-maker-6); the engine's cause is not known

**What was seen**: a small GIF (240 x 160) took 1.7 s (Dot Maze, 48 pictures), 5.2 s (Dead Days, 112) and 13.8 s (Grid Sprint,
372) to load by `set the filename of image ... to "//wsl$/..."`. Likely the cause of the 13 Dec GIF test that held OXT-Beyond for
many minutes (twelve full-size GIFs from \\wsl$). With no window on Linux the same files load in 1 to 56 ms.

**Cause**: not the unpacking. Reading the bytes with `url ("binfile:" & tFile)` took 3 ms and `set the text of image` 6 ms for
Dot Maze; the filename way seems to read the file in many small pieces over the \\wsl$ share.

**Work round**: read the bytes, set the text (`Screens.MenuSetPic`): GIFs 6 to 65 ms, stills 3 to 4 ms. The image keeps the
file's name in `uScreensFile`. Anything else that loads pictures by filename from \\wsl$ should do the same.

**Log**
- 14 Dec 2026: opened, worked round (Opus).
