# 0064: the Game Player in the Python window: stray lines with effects, no pause menu

**Status**: pause menu fixed; stray lines no longer seen, cause not known, 20 Dec 2026 (xtalk_py branch `python-menus`, tube s1-19)

1. With outerGlow on the Game Player's line graphics (many strokes in one graphic) a straight line crosses the card for each glowing
   graphic. LiveCode 9.6.3 and OXT-Beyond draw the same game right (pictures: LIB_LLMOUT/ef-01_pictures). Cause not looked for; start at
   xtalk_py/xtalk/stack/effects.py (make / grow / blur / draw).
2. Escape shows the plain PAUSED message, not the menu: Screens.BuildMenu stops at `the fontNames`, which the Python runtime does not
   have. LIB_SCREENS on main uses it too, so this is older than ef-01.

Seen by opening LIB_DEV game_launch's GL.Open in an xtalk Session. xtpy_game does not show either: it plays through the xRay bench.

**20 Dec.** The pause menu and its pages show (`the fontNames` is there). The stray lines: Squad Buggy and Dot Maze with an outerGlow on every line
graphic, opened through GL.Open, show none. Suspected cause: a polygon or curve with NO points was drawn as a diagonal over its rect (it now draws
nothing, as LiveCode). Put back as a trial, the line did NOT return, so that is not proven. If it shows again, reopen with the game and the glow used.
Play: `xtalk_py/tools/play_xt.sh SquadBuggy`.
