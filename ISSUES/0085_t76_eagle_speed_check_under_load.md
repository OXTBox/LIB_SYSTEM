# 0085: t76 Eagle Dive's speed check fails when many tests run at once

**Status:** open (a test's timing, not the game)

**What we saw:** the whole test run of 22 Dec with 10 parts at a time: "under 25 ms a frame" failed with 25.1 ms.

**Cause:** the machine was busy. Alone, three times: 14.4, 14.6 and 14.5 ms, all passed.

**Workaround:** on the runner's KNOWN list. When it fails, run it alone: `run_all_tests.sh --only t76_eagle`; over 25 ms then is real.
**Fix (when wanted):** the runner does the speed checks by themselves after the others.

**Log:**
- 22 Dec 2026: seen in tg-04's run (the usual is 6 parts at a time).
