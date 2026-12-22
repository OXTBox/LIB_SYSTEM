# 0075: Python engine: a `catch` gets Python's own words, not LiveCode's numbered error lines

**Status**: open (22 Dec 2026)

**What we saw**: LIB_SCREENS/tests/t104_my_script.txt passes in OXT-Beyond and 9.6.3 but fails one check in xtalk_py
(tools/run_xtalk_tests.py): "a run-time mistake: caught, said, the host not told got [false|] want [true|]".
lib_screens' Screens.RunItem catches a mistake in the menu's own script and reads `item 1` (error number) and
`item 2` (line in that script) of `line 1` of the caught error; Screens.ScriptWords turns the number into words.

Measured 22 Dec 2026 (same body in both headless engines, OXT-Beyond and LiveCode 9.6.3 alike): a button script
`on menuPick.sound pName` / `put 1 + "x" into pName` / `end`, run by `dispatch "menuPick.sound" to tB` inside `try`,
gives `catch tErr` this text:

    395,2,1
    465,2,1
    241,2,1,menuPick.sound
    353,0,0,button id 1003 of card id 1002 of stack "ErrS"
    675,10,1,menuPick.sound

xtalk_py gives `expression: bad operand` (and leaves `it` as the button's long id; LiveCode: empty).

**Cause**: xtalk_py's statements carry no script line numbers and its errors have no LiveCode error numbers;
both `interp.x_try` and the transpiled `try` (transpile.s_try, the path tests run) put `str(e)` into the catch variable.

**Fix / workaround**: none yet. Needs: the xTalk line on each statement (parser), an error-number table for the
common errors (395/465 = bad operand, 219 = can't find handler, ...), and the "number,line,col[,word]" lines
(innermost first, one line per handler/object on the way out) in both try paths. Changes what every script's
catch sees, so measure more cases first (docs/LIVECODE_FACTS habit).

**Discoveries**: scripts that only test `tErr is empty` or show it to the user are not affected.

**Log**
- 22 Dec 2026: found in the tg-02 "every test set green" pass (t104 in the Python engine).
