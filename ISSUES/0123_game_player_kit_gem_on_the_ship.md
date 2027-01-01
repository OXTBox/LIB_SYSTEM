# 0123: the Game Player kit's sample game sometimes starts with a gem already taken

**Status**: open (found by chance)

**What we saw** (1 Jan 2027): `LIB_DEV/tests/t_game_player_kit.txt` failed in the full run ("starts at level 1": 4 gems left, score 10), then twice in four runs alone.

**Likely cause** (read, not proven): `LIB_DEV/Game_Player_Kit/Vibecode3D_Play_MyGame.livecodescript`, lines 36 and 37, puts gems at random places, and one may land on the ship in the middle.

**Fix, not made**: choose another place while a gem is too near the ship.

**Log**
- 1 Jan 2027: opened (Opus).
