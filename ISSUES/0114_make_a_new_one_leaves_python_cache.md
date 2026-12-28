# 0114: "Make a new one" leaves Python's cache files in the program's folder

**Status**: fixed (LIB_COMFY, 28 Dec 2026); still in the public zip 0.9.1

**What we saw** (28 Dec 2026, Setup 0.9.3): after one "Make a new one" in the installed Comfy Games, 13 files in `__pycache__` folders under
`Vibecode3D Common/LIB_COMFY`. The uninstaller removes only what is in its log, so these files and their folders stay behind.

**When**: only where the user may write in the program's folder (a folder of their own choice). In C:\Program Files Python should not be able to
write them; not tried there.

**Fix**: `CG.MakeCommand` in `LIB_COMFY/Player/comfy_games.livecodescript` starts Python with `-I -B` (it was `-I`): no cache is written. Tried in an installed copy.
The same goes for the zip's next version (tube zp-01).
