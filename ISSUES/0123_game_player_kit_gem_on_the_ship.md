# 0123: the Game Player kit's sample game sometimes starts with a gem already taken

**Status**: fixed and merged, 1 Jan 2027

**What we saw** (1 Jan 2027): `LIB_DEV/tests/t_game_player_kit.txt` failed in the full run ("starts at level 1": 4 gems left, score 10), then twice in four runs alone.

**Cause** (proven 1 Jan 2027): `LIB_DEV/Game_Player_Kit/Vibecode3D_Play_MyGame.livecodescript`, lines 36 and 37, puts gems at random places, and one may land on the ship in the middle. A gem put there on purpose gives the same three failing lines; by chance it came in 13 of 200 starts of level 1 (about 17 expected).

**Fix**: `MyGame.StartLevel` chooses another place while a gem is within 60 of the ship both ways (touching is 30), at most 50 tries, so it can never freeze (the owner's worry about `repeat forever`). New check in the test: 300 starts over all levels, none with a gem already taken; the old game fails it, the new one passed 100 runs in both engines.

**Log**
- 1 Jan 2027: opened (Opus).
- 1 Jan 2027: cause proven, fixed on a branch (Opus).
- 1 Jan 2027: full test set 304 of 306, the two others have tickets; merged (Opus).
