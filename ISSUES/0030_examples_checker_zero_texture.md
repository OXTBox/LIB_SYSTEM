# 0030 check_examples_xt: texture stand-ins answered 0x0 (28 Nov 2026)

**Status:** fixed (bridge branch raylib-examples, 3592b3a)

**What we saw:** the SMOKE step of xt3D_Raylib_Livecode_Bridge/tools/check_examples_xt.py threw in
models_billboard_rendering (`sTW / sTH`): the stand-in xt3d_TextureInfo answered "0,0,0,..." so a texture's height
was 0.

**Fix:** stand-ins for xt3d_TextureInfo ("1,256,256,1,7") and xt3d_ImageInfo ("256,256,1,7") in STUB_ANSWERS.
All 97 examples pass.

**Log**
- 28 Nov 2026: found and fixed (Opus).
