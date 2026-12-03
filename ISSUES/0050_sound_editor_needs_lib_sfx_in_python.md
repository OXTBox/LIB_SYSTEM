# 0050: the sound editor cannot run in the Python engine (no LIB_SFX), so it is not recorded

**Status**: open (for x1-20 / LIB_GIF)

**What we saw** (3 Dec 2026, LIB_GIF f1-08): LIB_AUDIO/livecode/AUDIO.livecode alone is a shell (a title and a text
box: 0 changed frames in 6 s); its kit window is filled by lib_audio from inside a game, and the SOUND EDIT window
(lib_sound_edit) needs LIB_SFX (lib_sfx + the C:/xtsfx extension, Windows only). The tools log records only the
shell (recipe AudioWindow; TOOLS.txt: partly).

**Fix / workaround**: a Python twin of LIB_SFX's rfxgen calls (as xt3d has one), or record the editor in LiveCode
itself (by hand, his f1-11 recordings), or a recipe that opens the AUDIO window from a game.

**Log**
- 3 Dec 2026: opened (Opus).
