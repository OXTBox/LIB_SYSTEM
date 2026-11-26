# 0026 xtalk_py: the owner's first play of uDead in the Python window (25 Nov 2026, night)

**Seen by the owner** (tools/play_xt3d.sh): the close box took about a minute; Escape did nothing; mouse look
turned the wrong way or not at all; it slowed to 4 fps. Also caught by the game's own try: GameNotes could not
install (`insert script ... into front`).

**Found and fixed** (xtalk_py branch `phase3-play-fixes`, not merged):
- Close box: View checks it after every drawn frame (main loop, waits, menus, dialogs); in play mode the report is
  written and the program ends at once (os._exit). Cause of the minute: not proven. Shutdown measured fast on a
  hidden window (xbStopGame 0.02 s), so the likely cause is the old teardown on X11, which is now skipped. The
  report prints the longest frame, so his next play settles it.
- Escape: it did reach the game (the stats froze at about frame 1200: the game had ended), but the window kept
  the last picture. Now, in play mode, Escape frees the mouse and keys (a corner label says so), Escape again
  takes them back. The window closes when the game ends.
- Nothing here has run in a real window yet: everything was checked with hidden windows and faked input.
- Mouse look: uDead sets lockCursor (not cursor none) and puts the mouse back to the centre each frame. We never
  grabbed the mouse and WSL ignores the move, so each frame's "distance from the centre" kept growing. Now a
  script that sets the screenMouseLoc while lockCursor is true gets the grab. Hidden test: a fake mouse turns yaw
  only, pitch only, and stops when the mouse stops. Not yet seen with a real mouse.
- Front scripts (insert/remove script, the frontScripts), `the defaultStack` = stack "Name" (measured),
  `value(expr, object)`, `the system date` = 11/25/2026 (measured). GameNotes now opens (` key) and saves.
- `put x after URL "file:..."` replaced the file (both run modes); now it adds, and a read sees the sandbox copy.
  His notes go to the sandbox copy of the inbox and into the play report, not the real inbox.
- Freed (Escape): the game sees a still mouse and the real pointer is never moved.
- 4 fps: not a leak. After R (rush), 48 `uDead.Blood` splats (51 -> 119 objects) and step 24 -> 150 ms. Each
  object costs about 3x what it costs in LiveCode (an estimate from the 19 Nov table at ~45 objects, not measured
  at 119). Speed is its own job (hot spots: UpdateObjectTransforms,
  uDead.FieldWork, number to text).

Open: `Users.Driver` (LIB_USERS is not loaded by the bench; the game's try catches it). `the long system date`
does not parse yet.
