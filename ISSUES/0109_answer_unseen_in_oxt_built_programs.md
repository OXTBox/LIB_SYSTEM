# 0109: a program built in OXT-Beyond quits instead of showing its message

**Status**: fixed in the Game Player launcher (branch game-player-kit, LIB_DEV)

**What we saw** (25 Dec 2026): Renameable_Game_Player_Launcher built in OXT-Beyond 0.2.7: with no such game, or no projects folder above it, it ended after a second
with no message. The one built in LiveCode shows it.

**Cause**: the program starts with its Answer Dialog already marked as open (mode 5). `answer` then comes back at once, `it` holding "answer plain ..." (as `ask` in 0099).
Why the builder leaves it so is not known. Not the cause, tried: the IDE's "save changes?" question open during the build; the geometry library.

**Fix**: before the first `answer`: `lock messages`, `close stack "Answer Dialog"`, `unlock messages` (Launcher.Say). Checked: the window is visible and waits.

**Discoveries**
- The old geometry notes in a stack (cREVGeometry... property sets) make the builder add its geometry library, which throws in the finished program when a card opens. Take them off first.
- `revIDESetUnedited "<stack>"` before `revSaveAsStandalone` avoids the save question, which stops the bridge until somebody clicks.
- The itch.io programs (Script_Launcher.exe) show their "Unzip everything first" message: not touched by this.

**Log**
- 25 Dec 2026: opened and fixed (Opus).
