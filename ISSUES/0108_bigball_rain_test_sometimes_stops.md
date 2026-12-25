# 0108: the Big Ball rain test fails now and then

**Status**: open, small

**What we saw** (24 Dec 2026, one full test run): OXT-BEYOND/tests/t76_bigball_rain.txt, "it lands (frames) and its ring is removed" got 6/true/true, want
0/false/true: the falling thing stood still 6 frames above the ground for the rest of the 60 steps. Alone afterwards: passed five times of five.

**Cause**: not known. A guess: places are random, and now and then the round ends (a hit) while the thing falls, so nothing moves any more.

**Fix / workaround**: run it alone. If the guess is right, the test should pick a place away from the player. run_all_tests.py knows this ticket.

**Log**
- 24 Dec 2026: opened (Opus). Nothing in the game or the engine changed that day's night.
