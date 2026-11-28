# 0031 xtalk_py: two scripts LiveCode refuses to compile run in Python (28 Nov 2026)

**Status:** open (found while writing raylib examples; the examples were fixed, the Python parser not yet)

**What we saw:** the LiveCode 9.6.3 compile check (check_examples_xt) refused these; the Python engine ran them:

1. A parameter named `pI`: xTalk names ignore case, so it is the constant `pi`. LiveCode: compile error 170/165 on
   the handler line (`on xtExArrow pI, pR, pG, pB`). Same family as 0029 (`sb`/`btn`/`fld` as variables).
2. A one-line `if c then x` directly before an `else if ... then` line inside a block `if`:

       if xt3d_IsKeyPressed(262) then
          add 1 to sEaseX
          if sEaseX > kNone then put 0 into sEaseX
       else if xt3d_IsKeyPressed(263) then
          ...
       end if

   The one-line if takes that else (known pitfall), which leaves the outer if without its end: LiveCode compile
   error 190/186/166/165 at the handler's end. Python reads it the way the writer meant.

**Why it matters:** a script that runs in Python but not in LiveCode looks fine to anyone testing in Python only.

**Fix (not done):** the parser should refuse both, with LiveCode's error, like the golden tests do for other errors.
Measure first (`lcmcp --standalone`): which other constant names (`empty`, `quote`, `return`...) are refused as
parameter and variable names.

**Log**
- 28 Nov 2026: found (Opus), examples core_input_virtual_controls and shapes_easings_testbed rewritten.
