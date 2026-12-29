# 0117: "our apps in Python" goes over its time in a full test run

**Status**: workaround (a longer limit for this one test)

**What we saw** (29 Dec 2026, two full test runs in a row; twice on 28 Dec as well): xtalk_py/tests/test_own_apps.py "over 300 s". It is stopped then,
and its log is empty, so it looks like a hang.

**Cause**: it is slow, not stuck. Alone it says ALL OK in 149 to 161 s (three runs, 29 Dec), but the full run has six test sets at once on four processor cores.
In the runs where it passed, it was under 300 s.

**Fix / workaround**: run_all_tests.py gives this test 600 s (LONGER); all others keep 300 s. A real hang still shows, five minutes later.
Making the test itself quicker was not tried.

**Log**
- 29 Dec 2026: opened, the limit raised on the owner's word (Opus).
