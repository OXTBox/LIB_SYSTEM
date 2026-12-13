# 0048: energy editor: openCard looks for group "Stage" before it is made (Python engine)

**Status**: fixed 12 Dec 2026 on xtalk_py branch `lock-messages` (not merged yet)

**What we saw** (3 Dec 2026, LIB_GIF f1-08, energy_editor.livecodescript opened hidden from a fresh harvest)
- 4 script errors: `openCard card "Editor" of stack "energy_editor": no such object: group "Stage"`. The stage is
  made by Ed.BuildStage (`create group "Stage"`). The effects still play (211 changed frames in 15 s).

**Cause**: the Python engine, not the editor: in LiveCode the editor has no such problem. Two faults:
1. `lock messages` did nothing in xtalk_py. Ed.Build locks messages while it makes its cards; here every `create card`
   and `go card` still sent openCard, before group "Stage" was made.
2. When preOpenStack goes to another card, openStack must go to the new card, and preOpenCard / openCard are sent
   only if the opening's first card is still the current one. xtalk_py kept sending all of them to the first card.

**Fix / workaround**: both built as measured in 9.6.3 (xtalk_py docs/LIVECODE_FACTS.md "lock messages"), 34 new
checks in tests/test_stack.py. The editor script is unchanged.

**Log**
- 3 Dec 2026: opened (Opus).
- 12 Dec 2026: measured in LiveCode, cause found, fixed (Opus, tube f1-12). 67 games surveyed before and after: no new errors.
