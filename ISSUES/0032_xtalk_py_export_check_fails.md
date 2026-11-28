# 0032 xtalk_py: tools/export_check.py fails on main (28 Nov 2026)

**Status:** open, not looked into

**What we saw:** `tools/export_check.py` answers "state, locals, pictures: DIFFERENT" and "native calls: DIFFERENT",
on main as well as on branch raylib-examples-py, so it was not made by the 28 Nov work. Seen 28 Nov, noted in
xtalk_py/docs/HANDOFF_2026-11-28.md as "worth a look".

**Next:** run it on main, find which export (tools/export_py.py GAME -> exports/GAME) and which state differs; check
whether the exports are simply stale (made before the 25-27 Nov runtime changes) before calling it a bug.

**Log**
- 28 Nov 2026: logged (Opus).
