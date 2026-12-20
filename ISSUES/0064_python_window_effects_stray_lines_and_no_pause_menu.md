# 0064: the Game Player in the Python window: stray lines with effects, no pause menu

**Status**: fixed 20 Dec 2026 (xtalk_py branch `python-menus`, tube s1-19)

1. With outerGlow on the Game Player's line graphics (many strokes in one graphic) a straight line crosses the card for each glowing
   graphic. LiveCode 9.6.3 and OXT-Beyond draw the same game right (pictures: LIB_LLMOUT/ef-01_pictures). Cause not looked for; start at
   xtalk_py/xtalk/stack/effects.py (make / grow / blur / draw).
2. Escape shows the plain PAUSED message, not the menu: Screens.BuildMenu stops at `the fontNames`, which the Python runtime does not
   have. LIB_SCREENS on main uses it too, so this is older than ef-01.

Seen by opening LIB_DEV game_launch's GL.Open in an xtalk Session. xtpy_game does not show either: it plays through the xRay bench.

**Fixed 20 Dec.** The window drew a polygon, curve or line that has NO points as a diagonal over its rect; it now draws nothing, as LiveCode.
Squad Buggy and Dot Maze with an outerGlow on every line graphic, opened through GL.Open: no stray line (the old picture was not made again
first, so the cause is likely, not proven). `the fontNames` is there, and the pause menu and its pages show. Play: `xtalk_py/tools/play_xt.sh SquadBuggy`.
