# 0029 xtalk_py: a variable named sb, btn or fld compiles in Python but not in LiveCode (28 Nov 2026)

**Status:** fixed 28 Nov late (xtalk_py branch reserved-words, on top of const-names; waits for the owner's look)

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
- 28 Nov 2026 late: x1-19 (owner pointed at the Dictionary's SQLite and the LiveCode GitHub docs). Decoded api.sqlite
  (9.6.3 + OXT-Beyond), added the engine token table, measured 3719 words x 13 places on both engines: 1269 refused
  as a declaration/parameter, 49 as a repeat variable, 466/469 as a put/arith target. The parser now loads the
  generated table (xtalk/reserved_names.py) and refuses exactly where 9.6.3 does (test_measured sweeps the whole
  table). Found on the way: `put 1 before of item 2 of L` compiles (stray `of` skipped; parser fixed), OXT-Beyond
  refuses 3 words 9.6.3 takes (Seth notes 8), Spark's Bat Duel draft uses `sBs` (= sbs). Facts: LIVECODE_FACTS.md (Opus).
