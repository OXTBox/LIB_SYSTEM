# 0057: a games survey drew 16 games darker for a few minutes

**Status**: open (matters for x1-20, which leans on these surveys)

**What we saw** (12 Dec 2026, xtalk_py tools/games_survey.py, 4 jobs): in one full run of `main`, the games from Canyon
to FloppyFlynn (16 in a row) had 10 to 40% fewer lit pixels than in two later runs (Canyon 16.91% against 22.14%). The
games before and after them were the same. No errors. Canyon and FareDash run again on that same `main` version, twice: the bright
values each time.

**Cause**: not known. Not the saved settings (Config files unchanged since 10 Dec) and not the engine version.
The full test list was running beside the survey at that time: a guess, not checked.

**Workaround**: when a block of neighbours differs in a survey, run two of them again before blaming a change; run
the survey alone.

**Log**
- 12 Dec 2026: opened (Opus).
- 22 Dec 2026 (tg-06): seen again: the 01:41 survey had BlockCityHustle (38.14%), DeadDays, FareDash darker than now (45.76%, the same in 6 runs:
  6 at a time, alone, two HOME folders, the morning's bench, the morning's xtalk_py). So not the code and not HOME; the cause stays unknown.
