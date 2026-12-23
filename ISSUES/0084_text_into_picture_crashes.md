# 0084: text drawn into a picture crashes the IDE (font missing, empty text, size 0)

**Status:** fixed 22 Dec 2026 (bridge + xtalk_py); in the owner's DLL of 22 Dec 16:39; not in the 0.1.0 download

**What we saw:** textures_image_text, run in the Python engine without raylib's pictures and fonts, ended in a segmentation
fault. The DLL of 2 Dec does the same in a test without the IDE: in LiveCode / OXT-Beyond the whole program would close.

**Cause:** raylib itself, two holes in `ImageTextEx` (used by ImageText, ImageDrawText, ImageDrawTextEx):
1. a font whose file was missing has no letters, and raylib reads them all the same (DrawTextCodepoint and GetGlyphAtlasRec too);
2. text less than a pixel wide or high (empty text, size 0) makes it scale a picture to nothing, which spoils memory.

**Fix:** the bridge (gen_xt3d.py `FONT_NEEDS_GLYPHS`, `TEXT_AS_IMAGE`) and its Python twin: a font without letters becomes raylib's
default font, as raylib's own DrawTextEx does; text that comes out empty draws nothing and answers 0.

**Log:**
- 22 Dec 2026: found in tg-04 while checking 0042; fixed; `tests/lcrun/run.sh` fails with the 2 Dec DLL and passes with the test build.
- Not reported to raylib (the owner's word first).
- 22 Dec 2026, 16:39: he rebuilt; `tests/lcrun/run.sh` passes with his DLL.
