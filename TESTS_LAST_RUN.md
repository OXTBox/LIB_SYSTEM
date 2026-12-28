# Tests, last run 2026-12-28 0225

Written by `LIB_SYSTEM/tools/run_all_tests.sh` (every test set, in parts at once). Whole outputs: `logs/tests_2026-12-28_0225`.

Not ok without a ticket: **2**.

| Group | parts | ok | FAIL | HANG |
|---|---|---|---|---|
| lc | 221 | 219 | 2 | 0 |
| py | 40 | 39 | 0 | 1 |
| xtpy | 33 | 31 | 2 | 0 |
| mcp | 10 | 10 | 0 | 0 |

## Not ok (5)

- **FAIL** lc `OXT-BEYOND/tests/t27_vibe_launcher.txt` **NO TICKET**: FAIL every title listed (66 + 5 tools; iGame3D XT and uDead Hiding Test held back) got [67] want [71] / FAIL Tools filter (2 + 5) got [3] want [7] / FAIL two of the user's own are listed, the folder with changes only is not got [69] want [73] / FAIL and finds the shared libraries got [false] want [t
- **FAIL** lc `OXT-BEYOND/tests/t48_lib_input.txt` (ticket 0074 (shell empty after deleting the Hunter player, OXT-Beyond only)): FAIL throwaway folder removed got [true] want [false]
- **HANG** py `xtalk_py/tests/test_own_apps.py` **NO TICKET**: over 300 s
- **FAIL** xtpy `python engine: LIB_SCREENS/tests/t101_games_list.txt` (ticket 0101 (speed check in the Python engine, fails under load; run it alone: it must pass)): FAIL a step under 33 ms (worst 48 ms) got [false] want [true]
- **FAIL** xtpy `python engine: LIB_SCREENS/tests/t104_my_script.txt` (ticket 0075 (Python error text has no LiveCode numbers)): FAIL a run-time mistake: caught, said, the host not told got [false/] want [true/]

## Not run, on purpose

- `LIB_COMFY/tests/chain_test.py`: needs ComfyUI's Python (torch / numpy)
- `LIB_COMFY/tests/kit_test.py`: a maker, not a check (writes games for a kit and seed)
- `LIB_EDITOR/tests/headless.sh`: a tool the editor tests use (needs an example name)
- `LIB_FONT/tests/bitfontmaker2_test.py`: needs Pillow, which no Python here has (Windows Python: run by hand)
- `LIB_GIF/tests/same_twice.sh`: records GIF logs twice (minutes); run by hand when the GIF maker changes
- `LIB_HOWTO/tests/play_step.sh`: a player for the owner (a window), not a check
- `LIB_HOWTO/tests/play_step_xt3d.sh`: a player for the owner (a window), not a check
- `LIB_VectorMap/tests/check_table.py`: reads every repo's reflog: holds only on the machine the work was done on (it is this one: run by hand)
- `Python engine: LIB_SCREENS tests that open Menu_Screen_Maker.livecode`: a binary stack: the Python engine opens harvests and script files only
- `Python engine: LIB_SCREENS/tests/t105_maker_script_tab.txt`: opens the binary Maker stack
- `Python engine: LIB_SCREENS/tests/t118_snow_and_sparkles.txt`: opens the binary Maker stack
- `Python engine: LIB_SCREENS/tests/t119_ship_shoots_the_words.txt`: opens the binary Maker stack
- `Python engine: LIB_SCREENS/tests/t85_options_memory.txt`: one check wants no screen; the Python engine reports the real screen (1.15 is right there)
- `Python engine: LIB_SCREENS/tests/t95_fade.txt`: export snapshot needs drawn pixels; it opens the binary Maker stack too
- `xtalk_py/tools/golden.py`: the LiveCode-measured golden cases: long (run in the background by hand)
