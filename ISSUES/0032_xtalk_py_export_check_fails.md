# 0032 xtalk_py: tools/export_check.py fails on main (28 Nov 2026)

**Status:** FIXED 28 Nov 2026 on xtalk_py branch `const-names` (tube x1-18; not merged)

**What we saw:** `tools/export_check.py` answers "state, locals, pictures: DIFFERENT" and "native calls: DIFFERENT",
on main as well as on branch raylib-examples-py, so it was not made by the 28 Nov work. Seen 28 Nov, noted in
xtalk_py/docs/HANDOFF_2026-11-28.md as "worth a look".

**Next:** run it on main, find which export (tools/export_py.py GAME -> exports/GAME) and which state differs; check
whether the exports are simply stale (made before the 25-27 Nov runtime changes) before calling it a bug.

**Log**
- 28 Nov 2026: logged (Opus).
- 28 Nov 2026 evening: cause 1 = both exports stale (made 25/26 Nov, before 5 natives were added): made again, state
  SAME. Cause 2 = a real bug since x1-12: make_stack moved to xtalk/session.py, the export redirected only
  xt3d_game_check.HOST, so it copied the host script from the bridge folder. tools/export_py.py now redirects
  session.HOST/BRIDGE too. uDead_CullTest and Antack: export_check PASS. Old exports kept in run_files/*_old (Opus).
