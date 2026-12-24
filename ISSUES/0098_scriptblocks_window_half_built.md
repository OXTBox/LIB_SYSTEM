# 0098: ScriptBlocks stops while it builds its window

**Status**: set aside 23 Dec

**What happens**: opening LIB_SCRIPTBLOCKS/livecode/ScriptBlocks.livecodescript throws error 594 and leaves 5 controls.

**Cause**: `Ed.Button`, line 86: `(the number of chars of pName > 8) * 40` multiplies true/false by a number. OXT-Beyond and LiveCode 9.6.3 both refuse it.

**Cure**: an `if` that adds 40 for the long names. Not done yet. (It also needs LIB_GENERICA, which is not public.)

**Log**
- 23 Dec 2026: opened (Opus), found by tg-10.
- 23 Dec 2026: the owner: ScriptBlocks is obsolete and does not ship (tube sb-01). Not fixed.
