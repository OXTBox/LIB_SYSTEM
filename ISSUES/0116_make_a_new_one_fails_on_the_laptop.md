# 0116: "Make a new one" cannot make a game on a second PC (Comfy Games, Setup 0.9.3)

**Status**: open, cause not found. Comfy Games is out of the Vibecode3D installer because of it (owner, 28 Dec 2026).

**What the owner saw** (28 Dec 2026, Windows 11 laptop, installed under Program Files): the games play and editing effects works, but Comfy Games
could not build a game. No level of the deep path under Program Files (x86) could be created, also with Vibecode3D run as Administrator.

**The owner's guess**: Python does not get the administrator rights. Not checked.

**What does not fit yet**: `CG.BuildFolder` (LIB_COMFY/Player) is written to send an installed copy to Documents/Data/Games/ComfyGames/games, not to
Program Files. So either that check does not work there, or the failure is somewhere else. Our own tests ran in folders on V: that anyone can write to:
they could not have shown it.

**To find out, on the laptop**: the exact words at the bottom of the Comfy Games window; the "make:" and "make failed:" lines of its log; which Python it found.

**When**: before ComfyGames-Setup (tube cg-02). The zip on itch.io has Comfy Games too (tube zp-01): try it from a protected folder and on the laptop first.
