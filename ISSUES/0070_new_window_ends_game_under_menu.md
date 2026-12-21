# 0070: a window made while a game plays under the Menu Screen Maker ends that game

**Status**: workaround (21 Dec 2026)

**What we saw**: test t119 made a small stack with `create invisible stack` while Rock Field played in the Maker; the Maker said "over, starts again",
and clicks for the next 1.5 s reached no game.

**Cause**: a guess, not traced: the engine library is in use (`start using`), so it hears the new window's open messages and stops playing.

**Fix / workaround**: make the window before the game loads, or with `lockMessages` true (as the Maker makes its own hidden stacks).

**Discoveries**: t118 waits for a running game before its click, taking this for DotMaze's own end; the spy window it makes may be the reason.

**Log**
- 21 Dec 2026: found while testing s1-30.
