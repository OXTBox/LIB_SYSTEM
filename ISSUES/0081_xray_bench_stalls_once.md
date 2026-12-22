# 0081: the xRay games bench gave no answer for a while, twice (not reproduced)

**Status:** closed (the owner used the window then)

**What we saw:** during tg-03's run of every game, Canyon (first try) and DotMazeLean gave no answer to the dev server for
25 s and ~80 s. Canyon's bench was then idle (0 CPU, window responding) but its token was gone (0079). After DotMazeLean the
bench showed its Games list, which only the Games button (xbListGames) puts up. Canyon ran 4 more times, DotMazeLean 3: ok.

**Cause:** unknown. Maybe the window was in use (a click, a drag, a popup holds LiveCode); maybe not.

**Log:**
- 22 Dec 2026: seen twice in tg-03; asked the owner whether he used the window then.
- 22 Dec 2026, owner: he opened the Games list around 4 AM.
