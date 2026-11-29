# 0029 xtalk_py: a variable named sb, btn or fld compiles in Python but not in LiveCode (28 Nov 2026)

**Status:** open (not fixed; the raylib example that hit it was renamed)

**What we saw:** `local sR, sG, sB` in a raylib example (textures_particles_blending) would not compile in LiveCode
9.6.3 (error 219 then 172 at the token `sB`). The Python engine's parser accepts the same script.

**Measured (28 Nov, LiveCode 9.6.3 server in WSL, `set the script` of a new stack):** `local sb` (any case),
`local btn` and `local fld` are refused (219,1,1,<name>); `local sQ`, `tB`, `kb`, `gb` compile. `sb` is LiveCode's
short name for a scrollbar, as `btn` for a button and `fld` for a field: object words cannot name variables.

**Python engine:** `xtalk.parser.parse_script` accepts `local sB`, `local btn`, `local fld`. A script that runs in
Python may therefore not compile in LiveCode. The full list of words LiveCode refuses is not measured yet (other
object words and their short forms: grc, img, sb, cd, bg, stack...).

**Next:** measure the list on the server, then make the parser refuse the same words (with a test), so a Python
check catches what LiveCode would.

**Log**
- 28 Nov 2026: found building raylib examples batch 3 (Opus); fact in xtalk_py/docs/LIVECODE_FACTS.md.
- 28 Nov 2026 night: same family, found in a raylib example (shapes_outlines_testbed): `local tO` is the word `to`;
  LiveCode refuses it (219,204,4,tO), the Python parser accepts it and runs. Constants are refused since 28 Nov
  (ISSUES 0031, xtalk_py branch const-names: REFUSED_NAMES); keywords (to, of, in, the...) and object words still
  to measure and add there (Opus).
