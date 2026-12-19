# 0064: the Game Player in the Python window: stray lines with effects, no pause menu

**Status**: open (18 Dec 2026, xtalk_py; found while testing tube ef-01)

1. With outerGlow on the Game Player's line graphics (many strokes in one graphic) a straight line crosses the card for each glowing
   graphic. LiveCode 9.6.3 and OXT-Beyond draw the same game right (pictures: LIB_LLMOUT/ef-01_pictures). Cause not looked for; start at
   xtalk_py/xtalk/stack/effects.py (make / grow / blur / draw).
2. Escape shows the plain PAUSED message, not the menu: Screens.BuildMenu stops at `the fontNames`, which the Python runtime does not
   have. LIB_SCREENS on main uses it too, so this is older than ef-01.

Seen by opening LIB_DEV game_launch's GL.Open in an xtalk Session. xtpy_game does not show either: it plays through the xRay bench.
