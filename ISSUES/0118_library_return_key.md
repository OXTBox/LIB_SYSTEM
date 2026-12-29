# 0118: the Library: Return starts nothing

**Status**: fixed (LIB_PUBLIC branch library-return-key, 29 Dec 2026; not merged yet)

**What we saw** (owner, 29 Dec 2026): the text says to press Return, and nothing happens.

**Cause**: only returnKey was handled. A field that has the focus gets returnInField / enterInField instead, also a locked list, and the list "Games" has the focus from the start.
So Return worked only after a click on a button. The help text field was not the cause: it was locked with autoHilite on already.
Found on the way: with the focus in the list, an arrow key moves the line but no title was chosen by it (selectionChanged comes, arrowKey does not), so Return would have started another
title than the one highlighted; and Control-C on selected text sends copyKey but copies nothing in the program.

**Fix**: all four key messages, selectionChanged for the list, copyKey. Not in the port's number field, nor on the port's page.

**For other stacks**: a "press Return" needs returnInField and enterInField too as soon as the window has a field that can have the focus.

**Log**
- 29 Dec 2026: opened and fixed (Opus). Tried in the real program with posted keys, 16 cases: Next_Steps_With_Claude/installer_helpers/library_keys_try.ps1.
