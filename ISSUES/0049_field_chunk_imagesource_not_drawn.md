# 0049: the imageSource of a char in a field is kept but not drawn (Python engine)

**Status**: open (for x1-20); half done 3 Dec 2026

**What we saw** (3 Dec 2026, LIB_GIF f1-08): BitEditor's glyph list sets `the imageSource of char 9 of line N of
field "Glyphs"` (each glyph's picture in its line). xtalk_py did not know the property on a chunk: "no such
object: *" stopped Ed.Init, so the map never opened (177 errors in a recording).

**Fix / workaround**: xtalk_py branch binary-digest: the value is kept per char offset (`image_sources` on the
field) and read back; the field still shows the `*`. Left: draw the image in the line (its height sets the line's),
move the offsets when text before them changes, htmlText `<img src=...>`. Measure in LiveCode first.

**Log**
- 3 Dec 2026: opened and half done (Opus).
