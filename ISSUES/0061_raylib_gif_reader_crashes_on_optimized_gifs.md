# 0061: xt3d_LoadImageAnim closes the whole program on some of our optimized GIFs

**Status**: worked round (15 Dec 2026, branch game-list-xray in LIB_GIF and xt3D_Raylib_Livecode_Bridge); not fixed in the C part

**What was seen**: the xRay GAMES list (tube s1-12): Down lit Antack, its small GIF was loaded with `xt3d_LoadImageAnim`, and the
games bench went to the desktop with no message. The same happens in a fresh bench with nothing else running, from `\\wsl$` and
from `C:\xt3d\gif_test\Antack.gif` alike. A missing file answers "0,0" (no crash).

**Narrowed** (each try in its own bench, `magick "Antack.gif[0-N]"`, still optimized):
- frames 1-2 and 1-9 load; frames 1-10 crash. Frames 9 and 10 are both "dispose = Previous" after frames that say "None"
  (Antack: 83 None, 23 Previous; frames trimmed to the part that changed, frame 2 is 1 x 1).
- Not the trigger alone: a made-up GIF with trimmed frames, one with two Previous frames after a None and a 1x1 frame, and a
  3-frame tiny GIF all load fine. So no small repro yet: the smallest known is frames 1-10 of a recording (his: never public).
- The same GIF with every picture whole (`magick Antack.gif -coalesce`, 106 frames) loads fine.

**Likely**: raylib's GIF reader is stb_image (`stbi_load_gif_from_memory`); its restore-to-previous handling, or a frame it
mis-sizes, writes outside its buffer. Not proven. The shim (`xt3d_LoadImageAnim` in xt3d_shim.c) only copies frame 1 after.
This is in the public raylib-xtalk v0.1.0. A real fix is C (decode the GIF ourselves, or a newer stb) and costs the owner a
rebuild (build.bat): not done.

**Work round**:
- `python3 -I LIB_GIF/python/small_gifs.py --xray GIF_LOGS/GIF_SMALL_...` writes `games_xray/<name>.gif` beside `games/`:
  coalesced, disposal None. All 71 loaded in one bench run (a name logged before each load): no crash; 66 ms typical,
  200 ms for one in ten, 2.3 s for Grid Sprint (372 pictures). 28 MB, local only like every GIF log.
- The games bench (`xbSafeGif`) gives raylib a GIF only when such a copy is there; any other GIF keeps its still.
- Anything else that calls `xt3d_LoadImageAnim` on a GIF it did not make (the gif player example, a user's file) can still crash.

**Log**
- 15 Dec 2026: opened, narrowed, worked round (Opus).

**20 Dec (tube s1-19):** the Python window has a GIF reader of its own (xtalk_py/xtalk/stack/pictures.py) and never calls that one. 4,553 frames of 71 of
our small GIFs were read; compared with their whole-picture copies, 25 or so frames of each, no colour is off by more than 4.
