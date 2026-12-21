# 0069: a game stops when one colour has more than 65535 points ("graphic : too many points")

**Status**: fixed 21 Dec 2026 (LIB_DEV, branch `menus-21dec`, not merged).

LIB_LLMIN/LIB_DEV/GAME_PLAYER_ERRORS.txt, 21 Dec 3:47:01 and 3:47:04: DotMaze, "drawing the paused game", error 896 in
Player.FxDraw. The owner was trying shapes on the Entity Editor's Shape tab.

**Cause:** the Game Player draws everything of one colour as one line graphic, and the engine (LiveCode and OXT-Beyond) refuses
more than 65535 points in one (the empty line between two strokes counts too, so 21845 separate lines): 65535 is accepted, 65536 is error 896. Dot Maze had 120 dots of one colour; a detailed model on
each is more than that. Which model it was is not in the log (the shape kept in the end was a cube).

**Fixed:** Player.SplitBatch cuts a batch over 65000 lines, at an empty line only, into batches of its own. Any game, any colour.
Not split: an opaque object, or what is drawn on top of one (each is one graphic by design).
Dot Maze itself: all dots are one graphic with markers now (the owner's idea), so its dots can't get there any more.

**Test:** LIB_DEV/tests/t_dotmaze_dots.txt (150 spheres of one colour, about 400,000 lines of points: drawn, no error), both engines.
The Maker's game under the menu (LIB_SCREENS game_under) has no shapes, so it was left as it is.
