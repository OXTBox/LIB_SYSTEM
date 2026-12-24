# 0102: BitEditor in the Python window: the list ignores clicks, the Filter seems to empty it

**Status**: fixed on branch bit-editor-feedback (xtalk_py), 24 Dec 2026; waits for the owner's look

**What we saw** (owner, 24 Dec): a click in the glyph list does not change the glyph; the Filter for a number clears the list, and emptying it does not bring the list back.

**Cause**: two things missing in the Python runtime.
1. The clickLine, clickText, clickChunk, clickField did not answer, so the list's click did nothing.
2. A field kept its old scroll when it got a new text. The filtered text was right, but shown from far below its end: an empty list.

**Fix**: both as OXT-Beyond and LiveCode 9.6.3 do it, measured (rules: xtalk_py/docs/LIVECODE_FACTS.md). Also `set the text of line 3 of field X` and `the value of x`.
Tests: xtalk_py/tests/test_fields.py, tests/test_own_apps.py bit.

**Log**
- 24 Dec 2026: opened and fixed (Opus).
