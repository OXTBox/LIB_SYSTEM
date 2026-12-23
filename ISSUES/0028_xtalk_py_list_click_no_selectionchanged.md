# 0028 xtalk_py: a click on a list field line sends no selectionChanged (28 Nov 2026)

**Status**: fixed 22 Dec (xtalk_py python-tickets)

**What we saw:** the raylib Examples browser (xt3D_Raylib_Livecode_Bridge/examples_xt/ExamplesBrowser.livecodescript)
updates its info panel on `selectionChanged` of its list field. In the Python runtime a real click (mouse_down /
mouse_up) on line 5 hilites line 5, but no `selectionChanged` reaches the field, card or stack script, so the
panel kept line 1.

**Cause:** the runtime's list-field click sets the hilitedLine and sends mouseDown / mouseUp only.

**Not measured yet:** that LiveCode 9.6.3 sends selectionChanged on a list click (believed so, from use). It needs a
shown window and a real click (the windowless standalone cannot click). Then: send it after a click that changes
the hilitedLine, and add a test.

**Workaround:** the browser also handles mouseUp on the list (works in both engines).

**Log**
- 28 Nov 2026: found by clicking through the browser in the Python engine (Opus).
- 22 Dec 2026 (tg-07): Measured with `click at` in the 9.6.3 standalone (a small stack opened off the screen, `go stack` first: then it can click). List field: mouseDown, selectionChanged, mouseUp, on the release, also for the same line. The Python window does the same, and an unlocked field no longer gets mouseDown / mouseUp. All kinds of field: LIVECODE_FACTS 22 Dec. A right click on an unlocked field does send mouseDown and mouseUp (measured, tested). Not measured: the arrow keys. The Examples browser keeps its mouseUp line; it only updates twice.
