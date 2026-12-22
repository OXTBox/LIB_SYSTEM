# 0083: t24 (Squad Buggy bomber from behind) failed once in a full run, passes alone

**Status:** open (seen once)

**What we saw:** run_all_tests 22 Dec 05:28: t24 "snipers ahead bring a bomber soon" / "from behind" false. Passed in the two full
runs before, and 3 of 3 alone right after. No game code changed that day.

**Cause (likely):** the test counts real time (frames paced to the clock) while six tests run at once: a busy machine, fewer frames
before its check. **Fix (when wanted):** count frames, not milliseconds, in t24.

**Log:**
- 22 Dec 2026: seen in tg-03's last full run.
