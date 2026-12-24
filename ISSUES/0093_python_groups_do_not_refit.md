# 0093: the Python window does not fit a group again round its controls

**Status**: fixed 24 Dec (xtalk_py branch energy-editor-python; waits for the merge)

**What we saw** (23 Dec 2026, tg-09): when a control in a group moves, is hidden or shown, the real engines make the group's rect fit its visible
controls again (and its margins), unless its lockLoc is true. Python leaves the group's rect as it was. In BitEditor the frames of
HeightTools and SlopeTools are one pixel off; nothing is drawn wrong there. A script that reads a group's rect after moving its controls gets the old one.

**Cause**: never built.

**Fix / workaround**: none yet. tools/own_apps_check.py names it as an allowed difference: take that line out when it is built.

**Log**
- 23 Dec 2026: opened (Opus).
- 24 Dec 2026 (em-01): built (model.py GroupObj): the rect fits the visible controls, margins and border; with lockLoc it stays, and what is outside
  is cut off in the picture. Same as both engines on every measured case; the line in own_apps_check.py is gone. Not built: the extra height of showName.
