# 0084: text drawn into a picture crashes the IDE (font missing, size 0 or tiny)

**Status:** fixed 22 Dec 2026 (bridge + xtalk_py); in the owner's DLL of 22 Dec 16:39; not in the 0.1.0 download

**What we saw:** textures_image_text, run in the Python engine without raylib's pictures and fonts, ended in a segmentation
fault. The DLL of 2 Dec does the same in a test without the IDE: in LiveCode / OXT-Beyond the whole program would close.

**Cause:** raylib itself, two holes in `ImageTextEx` (used by ImageText, ImageDrawText, ImageDrawTextEx):
1. a font whose file was missing has no letters, and raylib reads them all the same (DrawTextCodepoint and GetGlyphAtlasRec too);
2. text less than a pixel wide or high (size 0, a tiny size) makes it scale a picture to nothing: a division by zero.

**Fix:** the bridge (gen_xt3d.py `FONT_NEEDS_GLYPHS`, `TEXT_AS_IMAGE`) and its Python twin: a font without letters becomes raylib's
default font, as raylib's own DrawTextEx does; text that comes out empty draws nothing and answers 0.

**Log:**
- 22 Dec 2026: found in tg-04 while checking 0042; fixed; `tests/lcrun/run.sh` fails with the 2 Dec DLL and passes with the test build.
- 22 Dec 2026, 16:39: he rebuilt; `tests/lcrun/run.sh` passes with his DLL.
- 22 Dec 2026: draft report for raylib written, not sent: xt3D_Raylib_Livecode_Bridge/docs/RAYLIB_BUG_REPORT_0084.md. Tested on raylib alone (6.2 and master): cause 2 is a division by zero in `ImageResizeNN` (size 0, or tiny text in the default font); empty text by itself did not crash there.
- 22 Dec 2026: corrected: this ticket first said empty text crashed too. It never did: the old-DLL test got past the empty text and stopped at size 0. Post 46 said so as well.
- 22 Dec 2026: the owner posted both reports: https://github.com/raysan5/raylib/issues/6505 (size 0) and https://github.com/raysan5/raylib/issues/6506 (font missing). Open, no answer yet.
- 23 Dec 2026: Ray (raysan5) answered and closed both. **6505** (size 0): closed, no change named; "raylib users should be careful using the library". **6506** (font missing): raylib expects valid data from its users, by design, to avoid checking code everywhere; he reviewed this case all the same, commit 1bae02e: `DrawTextCodepoint` and `DrawTextCodepoints` now fall back to the default font. That commit does not touch GetGlyphInfo, GetGlyphAtlasRec, ImageTextEx or ImageResizeNN. Our guards stay. The owner: keep posting bugs as we find them.
