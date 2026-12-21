# 0068: the Python window does not know `the windowBoundingRect`

**Status**: fixed 20 Dec 2026 (xtalk_py, branch `window-bounding-rect`, not merged). Not replayed in the game.

LIB_LLMIN/LIB_DEV/GAME_PLAYER_ERRORS.txt, 20 Dec 4:19, 4:20 and 4:22: Canyon, "opening the Entity Editor":
`expression: unknown property "the windowboundingrect"`. The Game Player asks for it (LIB_DEV/livecode/game_player.livecodescript,
line 1529) to place the Entity Editor on the screen. LiveCode and OXT-Beyond know it: it is the screen without the taskbar.

**Fixed:** xtalk_py/xtalk/stack/host.py answers 0,0,1536,816. That value is a guess (a taskbar 48 high on a 1536 x 864 screen), not
measured on the owner's PC. A check in tests/test_stack.py (280 of 280 pass).
**Not tried:** opening the Entity Editor in Canyon in the Python window again.
