# 0110: a game player built in OXT-Beyond crashes as it closes

**Status**: fixed (branch game-player-kit, LIB_DEV)

**What we saw** (25 Dec 2026): the Game Player launcher built in OXT-Beyond 0.2.7 played well, then ended with exit code 5 (Windows: 0xc0000005 in the program itself), 8 of 8.
The launcher built in LiveCode and the itch.io programs (Script_Launcher.exe) end cleanly with the same scripts.

**Cause**: `quit` was called inside the closeStack of the game's window, which has destroyStack true. Why only this program falls over it is not known.

**Fix**: game_player's closeStack sends `GL.Quit` to the GameLaunch library 50 ms later; the window is gone by then. No GameLaunch in use (Comfy Games, the V: Library): `quit` at once, as before.
Checked: new 10 of 10, old 10 of 10, itch.io program 5 of 5 clean.

**Log**
- 25 Dec 2026: opened and fixed (Opus). No sign for a person at the keyboard: only the exit code and Windows' event log told.
