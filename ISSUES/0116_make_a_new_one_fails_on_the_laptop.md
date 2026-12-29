# 0116: "Make a new one" fails for Squad, Toss and Photon in an installed Comfy Games (Setup 0.9.3)

**Status**: open, cause found (29 Dec 2026), not fixed: Comfy Games is out of the Vibecode3D installer (owner, 28 Dec), so it waits for ComfyGames-Setup.

**What the owner saw** (28 Dec 2026, Windows 11 laptop, installed under Program Files): Comfy Games could not build a game; a very long path in the
status line, a quarter of it cut off. Running as Administrator changed nothing.

**Cause, reproduced here with the installed 0.9.3 on V:**: a file to READ is missing; it is not about rights or writing. Squad, Toss and Photon are remixes:
`kits/remix.py` `source_path` reads the original from `<projects>/LIB_GAMES/Vibecode3D_Games/Vibecode3D_Play_SquadBuggy` (VectorToss, PhotonBall).
An install has no LIB_GAMES folder: its games are in `vibeapps/common/<Title>/`. The message:
`FileNotFoundError: [Errno 2] No such file or directory: '...\\Vibecode3D Common\\LIB_GAMES\\Vibecode3D_Games\\Vibecode3D_Play_SquadBuggy.livecodescript'`.
The other seven genres (Pong, Bricks, Waves, Worm, Dodge, Lander, Rocks) make their game from the same install. Under All games the genre is random: 3 in 10 fail.
Not confirmed: which genre the owner pressed. If one of the seven failed too, there is a second fault.

**To fix, before ComfyGames-Setup** (tube cg-02): ship or find the three originals; try every genre from an installed copy, not one; the status line must show
a long message whole (short words there, the full text in the log).

**Log**: `%LOCALAPPDATA%\ComfyGames\logs\player.txt` (lines "make:" and "make failed:", the whole message).
