# 0101: t101's speed check fails while other tests run

**Status**: known, nothing to fix in the library

**What we saw** (24 Dec 2026, three full test runs): LIB_SCREENS/tests/t101_games_list.txt in the Python engine, "a step under 33 ms": 34 and 46 ms at worst
with six test sets at once. Alone: 9 ms, three times of three, the same before and after em-01.

**Cause**: it measures real time on a busy machine (as 0083 and 0085).

**Fix / workaround**: run it alone: it must pass. run_all_tests.py knows this ticket.

**Log**
- 24 Dec 2026: opened (Opus).
