# 0076: LIB_ig3d's Vibecode3D_core does not compile (t85 shows one failure)

**Status**: fixed 22 Dec 2026 on the owner's word: lines 7926 and 7958 now say `the stacksInUse` (LIB_ig3d branch all-tests); t85 passes, 78 checks, both engines.

**What happens**: OXT-BEYOND/tests/t85_popup_ink.txt compiles every script that pops its own menu.
One fails on both engines (OXT-Beyond and LiveCode 9.6.3): `LIB_ig3d/Data/Core/Vibecode3D_core.livecodescript`,
error 189,7926,40 "in". Lines 7926 and 7958 say `is among the lines of the stacks in use`; xTalk only knows
`the stacksInUse`. The line has been there since the file came into LIB_ig3d (2054a4a); the Vibecode3D copy of
the same script (`Vibecode3D/livecode/VIBECODE3D_LIB_MCP_11_11_2026_647PM.livecodescript`, lines 9620 and 9653)
was mended long ago ("DEBUGGED BAD SYNTAX").

This is a real fault in the file, not a stale test. The file is the owner's 12 Nov stand-in; LIB_ig3d/README.md
says nothing reads it and it is to move to LIB_LLMOUT/Read/LIB_ig3d/ when he says.

**Fix**: none yet; the file is his. One of:
- change the two lines to `the stacksInUse` (as the Vibecode3D copy did), or
- move the file out as README.md plans, and take it off t85's list.

**Log**
- 22 Dec 2026: looked at for tg-02 (every test set green). Known since 13 Dec (HANDOFF_2026-12-13_MENU_MAKER.md).
