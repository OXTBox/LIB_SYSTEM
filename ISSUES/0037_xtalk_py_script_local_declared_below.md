# 0037: xtalk_py shares a script local with handlers ABOVE its `local` line; LiveCode does not

**Status**: fixed 22 Dec (xtalk_py python-tickets)

**What we saw:** x1-16 round 1 (30 Nov 2026): four raylib examples read `sLights` / `sGuiOpen`, script locals
declared in shared parts that `tools/make_example_xt.py` appended below the example's own handlers. In the hidden
Python run everything worked (lights toggled, markers drawn). LiveCode would have given those handlers their own
empty variables: the keys and light markers would silently do nothing on his machine.

**Cause:** measured on the 9.6.3 server: a script with `put 42 into sShared` in a handler, then `local sShared`, then a
function returning it: the handler above the `local` line sees its own variable (a function above it answers the
literal `sShared`), the function below answers empty. A script local is shared only with the handlers that follow
its declaration. xtalk_py makes it script-wide.

**Fix / workaround:** in the examples: `_lights.xtinc` now goes above the example's part, and examples ask
`xtGuiOpenBox()` instead of reading `sGuiOpen` (bridge branch bridge-calls-1). In xtalk_py: not fixed yet; the
interpreter and the translator should treat a name used above its `local` line as a handler variable, as LiveCode
does (then this kind of bug shows up in the Python run too).

**Discoveries:** the LiveCode compile check, the bridge check and the stand-in run cannot see this either (undeclared
names compile). Recorded in xtalk_py/docs/LIVECODE_FACTS.md.

**Log:**
- 30 Nov 2026: found by review, measured on 9.6.3, examples fixed; engine difference left open.
- 22 Dec 2026 (tg-07): Python now gives a handler above the `local` or `constant` line its own variable, in all three run modes. Nothing of ours leans on the old way: 1,287 script files and 7,960 harvested scripts scanned, no hit (three examples looked like one: the word was the command `send`, not sEnd).
