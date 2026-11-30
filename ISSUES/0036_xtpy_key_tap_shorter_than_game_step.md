# 0036 xtpy: a `key` tap lasts one 16 ms frame, a game steps every 33 ms (29 Nov 2026)

**Status:** workaround

**What we saw:** testing the VectorMap card hidden in the Python engine (xtalk/session.py through the xt3d bench
host), `key l` sometimes did nothing: the card reads `the keysDown` in Game.OnUpdate, and the tap was down for one
frame (16 ms) only, so it could fall between two game steps (33 ms). `key v` right after worked by luck.

**Workaround:** in tests, hold the key for 4 frames (`hold l`, `frames 4`, `release l`): LIB_VectorMap/tests/play_hidden.py `tap()`.

**Next (if wanted):** make the `key` step keep the key in the keysDown until the next game step has run (or for
3 frames), so a tap is a tap for games that poll the keysDown. A real key press is longer, so players are not hit.

**Log**
- 29 Nov 2026: found with the VectorMap card (Opus).
