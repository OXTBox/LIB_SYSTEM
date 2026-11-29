# 0031 xtalk_py: a parameter named `pI` runs in Python, LiveCode refuses it (28 Nov 2026)

**Status:** FIXED 28 Nov 2026 on xtalk_py branch `const-names` (tube x1-17; not merged)

**What we saw:** `on xtExArrow pI, pR, pG, pB` (and `function xtExHit pI, pX, pY`): xTalk names ignore case, so
`pI` is the constant `pi`. LiveCode 9.6.3: compile error 170/165 on the handler line. Python runs it, but silently
wrong: inside the handler `pI` is still pi (checked 28 Nov: `xtArrow 3` returning `pI * 2` gave 6.283185).
Same family as 0029 (`sb`/`btn`/`fld` as variables).

**Why it matters:** a script that runs in Python but not in LiveCode looks fine to anyone testing in Python only,
and here it also computes the wrong thing.

**Fix (done 28 Nov):** measured, then `REFUSED_NAMES` in xtalk/parser.py. Original plan: the parser should refuse a constant name as a parameter or variable, with LiveCode's error.
Measure first (`lcmcp --standalone`): which constant names (`pi`, `empty`, `quote`, `return`, `space`...) are refused
as parameter and local names.

**Not a Python gap (checked):** a one-line `if c then x` directly before an `else if ... then` line inside a block
`if` broke the LiveCode compile of shapes_easings_testbed (error 190/186 at the handler's end). Python refuses that
snippet too (ERR). Odd: `tools/xtpy diff` asked LiveCode the same lines as a snippet and LiveCode answered 1, so
LiveCode's snippet path and its script compile do not agree on it. Write such ifs as blocks.

**Log**
- 28 Nov 2026: found (Opus); pI checked in Python; the if form checked in Python and as a LiveCode snippet.
- 28 Nov 2026: measured in LiveCode 9.6.3 (LIVECODE_FACTS "Constants cannot name variables"): every constant is
  refused as parameter/local/global/repeat variable/put target, plus end up down left right; `newline` is NOT a
  constant (Python had it as one: removed); crlf, linefeed, eof added. Parser refuses with LiveCode's error number;
  test_measured.py checks 12 cases; full test list passes; 568 corpus/harvest/game scripts: no new refusals (Opus).
