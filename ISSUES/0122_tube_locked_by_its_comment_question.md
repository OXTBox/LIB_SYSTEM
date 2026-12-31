# 0122: the Priority Tube freezes on "Leave comment..."

**Status:** fixed in the Tube (31 Dec 2026); open in the other boards (tube tb-02)
**Opened:** 31 Dec 2026 · **Area:** LIB_DEV/PriorityTube, programs built with OXT-Beyond

## What we saw
The owner's Tube stopped answering while they left a comment on a bubble. The program was not busy: its main window was switched off and a second window of its own,
with an empty title, stood at the left of the screen, away from the Tube. No comment was written. The program had to be ended; the order file was not harmed.

## Cause
`ask` opens the engine's own Ask Dialog, which locks the asking window until it is answered. In our built programs that dialog is unreliable (0099, 0109).
Why it could not be answered this time is not known.

## Fix
`ask` is gone from the Tube. The comment is typed in a box inside the Tube's window (`ptCommentOpen` and the handlers after it). While it is typed in, R, T, U, Delete and the arrows
belong to the text, and the 2-second reload waits. After saving, the file is read back; if the line is not there the words stay on screen.
Checks: OXT-BEYOND/tests/t40_priority_tube.txt, 67 on each engine. Built again with OXT-Beyond 0.2.7; the old program is kept as OLD_PriorityTube_2026-11-29_keepsake.exe.

## Discoveries
- `ask` is still used in board_canvas (Project Map, On Git or Not), status_browser, game_browser and audit.
- To see what a stuck program waits for: list its windows. A main window with enabled=False means a dialog of its own has it locked.
