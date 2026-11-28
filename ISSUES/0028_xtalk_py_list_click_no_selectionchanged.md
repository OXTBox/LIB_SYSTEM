# 0028 xtalk_py: a click on a list field line sends no selectionChanged (28 Nov 2026)

**Status:** open (worked around in the Examples browser; the runtime not changed)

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
