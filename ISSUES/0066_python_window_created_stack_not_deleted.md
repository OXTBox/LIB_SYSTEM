# 0066: the Python window cannot delete a stack that a script created

**Status**: fixed 20 Dec 2026 (xtalk_py branch `python-menus`, tube s1-19)

`delete stack "X"` after `create invisible stack "X"` throws "can't delete a stack here" (xtalk_py/xtalk/stack/host.py, delete_obj: only a
stack loaded from a file may go). Shape.FromScript makes one such stack for each drawing script and catches the error, so every drawn kind
leaves a hidden stack in memory: 19 for a level of Soft Landing, the same since Bat Duel. Seen in the log of tools/xt3d_game_check.py
("caught by a try (19x)"). The pictures are right. In LiveCode and OXT-Beyond the stack is deleted.

A second risk, not seen: the stack's name is the milliseconds, so two scripts in one millisecond would find the older stack there.

Not tried: let delete_obj call rt.forget_stack for a stack made by create_stack too (its filename is empty), with a test in
xtalk_py/tests/test_stack.py.

**Fixed 20 Dec.** `delete stack` removes every stack but the program's own, with the messages both engines send. A closed stack whose
destroyStack is true goes too: opening a game again in the Game Player left the old one behind. Tests in tests/test_stack.py.
