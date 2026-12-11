# 0056: Python runtime: `delete file` was an error

**Status**: fixed on branch `glow-per-game` (xtalk_py), not merged

**What was seen** (10 Dec 2026): `delete file tFile` stopped with "delete: can't delete that" (`Config.Clear` uses it).

**Fix**: in a real app window the file goes, as in LiveCode. In hidden tests and recordings only the sandbox's copy
goes: a real file of that name stays where it is and that run no longer sees it.

**Also found**: hidden runs READ the person's real saved settings (Documents/My Games/Vibecode3D/Config). gif_log.py
now pins the standard ones, so a personal glow never gets into a gallery.

**Checks**: tests/test_stack.py 209/209 (a real app window too).
