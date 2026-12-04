# 0052: t48 (LIB_INPUT) failed 2 checks: profile order, and Hunter walking only sometimes

**Status**: fixed (LIB_INPUT branch `input-test-fixes`, waits for his merge; t48 itself is in OXT-BEYOND/tests, not in git)

**What was seen** (3 Dec 2026, Opus, while building user keybinds): t48 gave 112/113 on main.
- "profiles listed": `Input.Profiles()` listed the folders in the disk's own order (Kid before Default).
  Already noted in 0006 (18 Nov) as a count problem; it was a real library fault.
- "Hunter: ...and I walks": failed on some runs only. The Vibecode3D engine steps by time passed; the test fired
  5 Player.Ticks within a few ms, so the game moved 0 or 1 step by luck. Hunter's rocks and hills are random too.

**Fix**: `Input.Profiles` sorts, Default first. t48: `set the randomSeed to 4242` before Player.Start, `wait 40
milliseconds` before every Hunter step, one step before the start place is read (it was empty: "it stands"
compared nothing with nothing), a check that the player has a place. 114/114 on both engines, three runs.

**Lesson**: a headless test that steps a game by hand must let real time pass between steps.

**Log**
- 3 Dec 2026: found and fixed (Opus), on his word "clean up your LIB_INPUT error finds".
