# 0048: energy editor: openCard looks for group "Stage" before it is made (Python engine)

**Status**: open (for x1-20)

**What we saw** (3 Dec 2026, LIB_GIF f1-08, energy_editor.livecodescript opened hidden from a fresh harvest)
- 4 script errors: `openCard card "Editor" of stack "energy_editor": no such object: group "Stage"`. The stage is
  made by Ed.BuildStage (`create group "Stage"`). The effects still play (211 changed frames in 15 s).

**Cause**: not looked into: the order of preOpenStack / building the Editor card / openCard in xtalk_py against
LiveCode, or the card current when the group is created.

**Fix / workaround**: none. Measure the message order in LiveCode first (a script-only stack that makes a card and
a group in preOpenStack).

**Log**
- 3 Dec 2026: opened (Opus).
