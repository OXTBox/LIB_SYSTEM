# 0103: BitEditor's Pack window never shows; the Python window has no floating windows

**Status**: fixed on branches bit-editor-feedback (LIB_BIT, xtalk_py), 24 Dec 2026; waits for the owner's look

**What we saw**: File > Open Pack... shows no window with the pack's maps (seen while writing the help page that explains it).

**Cause**
1. In every engine: the window was made with `create invisible stack`, and `palette` does not make an invisible stack visible (measured, both engines). It existed, unseen.
2. In Python: there was no `palette` at all.

**Fix**: BitEditor sets it visible. Python: a palette is drawn over the stack with its own bar; it can be moved, clicked, typed in and closed. While a message
runs in another stack, that stack is the defaultStack, then the old one is back (measured).
Tests: LIB_BIT/editor/tests/lc_help_test.txt, xtalk_py/tests/test_fields.py (send_stack), tests/test_own_apps.py bit.

**Not done**: in Python a floating window stays inside the main window; it can not be dragged out onto the desktop.

Also open in Python: the effective hiliteColor, borderColor and textFont of an object that has none answer empty (the engines: white, black, Helvetica).

**Log**
- 24 Dec 2026: opened and fixed (Opus).
