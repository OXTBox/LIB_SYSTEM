# Issue index (LIB_SYSTEM)

| # | Status | Title | Opened |
|---|---|---|---|
| [0001](0001_wsl_exe_cpu_and_slow_program_starts.md) | workaround | wsl.exe at ~60% CPU, Windows program starts 20-50 s: it was WSL, not our apps | 18 Nov 2026 |
| [0002](0002_vmmem_holds_4GB_idle.md) | open | vmmem keeps ~4 GB of RAM with nothing running | 18 Nov 2026 |
| [0003](0003_two_benches_on_port_8770.md) | fixed | Game Browser froze: two xt3d benches on port 8770 + shell() freezes | 18 Nov 2026 |
| [0004](0004_gad_base_follows_squad.md) | fixed | GAD battles: your Base followed the squad instead of its point (click hit your unit, not the place) | 18 Nov 2026 |
| [0005](0005_t39_two_on_git_or_not_checks_fail.md) | closed 22 Dec (stale test) | t39: On Git or Not "grey chip" and "ignored popup groups" checks fail (87/89), already on main | 18 Nov 2026 |
| [0006](0006_stale_test_counts_after_merge.md) | closed 22 Dec (stale tests) | after the merge: t46, t27, t17, t48 expect old counts (t22/t28 fixed: alias file) | 18 Nov 2026 |
| [0007](0007_lc_editor_test_rebuilds_real_biteditor.md) | open | lc_editor_test.txt rebuilds the real BitEditor.livecode in place (and throws at line 89); lc_feedback_1115 throws at Bit.Blank | 18 Nov 2026 |
| [0008](0008_biteditor_erases_glyphs.md) | bugged | BitEditor erases the glyphs completely (after the heights work); parked: procedural levels first | 18 Nov 2026 |
| [0009](0009_harvest_blocks_index_dropped_rows.md) | fixed | harvest_blocks rewrote the Data/Example index with only the last harvest (61 rows dropped) | 18 Nov 2026 |
| [0010](0010_shut_door_walkable_on_heights_branch.md) | fixed | a shut door (E07: ceiling at the floor) can be walked through with LIB_BIT on heights-floor-ceiling: green's meaning changed; doors now From Ceiling (LIB_EDITOR cards-heights) | 18 Nov 2026 |
| [0011](0011_nine_tests_stop_at_camera_reset.md) | fixed (22 Dec) | nine headless tests (t21, t23-t26, t33-t36) stop at Camera.Reset: their stand-in engine lacks the Rename Day names (as t22/t28 did) | 18 Nov 2026 |
| [0012](0012_settings_menu_in_play_hunter.md) | parked | Settings menu does not show during play in Hunter; after Settings, Escape = pointer tool + Developer card (Canyon fine) | 19 Nov 2026 |
| [0013](0013_game_player_has_no_sound.md) | fixed (branch sound-kit) | the Game Player plays no sound: Audio.Init makes players only in a "Viewport" group (found by LIB_HOWTO topic 16) | 19 Nov 2026 |
| [0014](0014_xtalk_names_pi_shadow.md) | fixed | a parameter named pI does not compile (it is the constant pi); a library that fails to compile only shows "can't find handler" | 19 Nov 2026 |
| [0015](0015_tab_key_games_vs_console.md) | closed | five games use Tab (Amazing_Couple, PromptAndGlazeMaze, VectorToss, PhotonBall, Thrmnlra) but Tab is now the console key; guard in (branch console-player): while a game plays Tab is the game's; keys picked 22 Nov (C swap, \\ Thrmnlra focus, Vector Toss ring always on) on LIB_GAMES branch tab-to-c; Photon Ball ring = per-match difficulty (LIB_COMFY photon-ring) | 22 Nov 2026 |
| [0016](0016_recursive_call_inside_call_args_loses_text.md) | workaround | a recursive function called inside another call's brackets lost the caller's text on OXT-Beyond (LIB_EMITTERS bolts lost their main line two branches deep); call it on its own line | 22 Nov 2026 |
| [0017](0017_held_keys_pile_up_crash_xt.md) | closed | two arrow keys held on the Genetic Anomaly star map crash the XT engine (key presses pile up as pending messages) | 22 Nov 2026 |
| [0018](0018_amazing_couple_missing_library_installed.md) | open | Amazing Couple shows a missing Lib warning on the installed copy (tester's PC) | 22 Nov 2026 |
| [0019](0019_tabletop_racers_crash_new_level.md) | closed | Tabletop Racers: a crash seen at a new level (not confirmed) | 22 Nov 2026 |
| [0020](0020_bat_duel_quits_on_arrow_keys.md) | closed 23 Nov (merged) | Bat Duel quits on the arrow keys: Left arrow went to card navigation (no arrowKey handler) | 22 Nov 2026 |
| [0021](0021_e13_teleporter_cloud_height.md) | closed 22 Dec (stale test: 265 is right) | E13 test: the teleporter lands at y 265, the test wants 231 (on main before lean-water-off) | 23 Nov 2026 |
| [0022](0022_switch_fact_was_wrong.md) | closed 25 Nov | xtalk_py: "switch is case-sensitive" in LIVECODE_FACTS was wrong (never measured); broke LightCycles3 in the Python runtime | 25 Nov 2026 |
| [0023](0023_xtalk_py_script_level_globals.md) | fixed (branch phase2-thorough) | xtalk_py: script-level `global` lines were ignored (900 survey errors) | 25 Nov 2026 |
| [0024](0024_xtalk_py_raycasting_frozen.md) | fixed (branch fast-translate) | xtalk_py: Raycasting_101 answered one key, then froze (slow interpreter + the window starved by re-sent messages) | 25 Nov 2026 |
| [0025](0025_xtalk_py_udead_hidden_rules.md) | fixed (branch phase3-xt3d) | xtalk_py: uDead via the xt3d host was black, then hung in hiding mode 1: array keys must ignore case, itemDel is per handler, delete item 1 of "3," is empty | 25 Nov 2026 |
| [0026](0026_xtalk_py_play_window_first_play.md) | fixed, MERGED 25 Nov (his play passed) | xtalk_py: first play in the Python window: slow close box, Escape lost, mouse look wrong, 4 fps (blood splats, not a leak) | 25 Nov 2026 |
| [0027](0027_xtalk_py_randomseed_ignored.md) | fixed (branch native-bench) | xtalk_py: `set the randomSeed` did nothing, so no two runs were alike (found by the bench) | 25 Nov 2026 |
| [0028](0028_xtalk_py_list_click_no_selectionchanged.md) | fixed 22 Dec (xtalk_py python-tickets) | xtalk_py: a click on a list field line sends no selectionChanged (LiveCode does, unmeasured) | 28 Nov 2026 |
| [0029](0029_xtalk_py_object_abbrev_as_variable.md) | fixed (branch reserved-words) | xtalk_py: `local sb` / `btn` / `fld` compile in Python, LiveCode refuses them (object words) | 28 Nov 2026 |
| [0030](0030_examples_checker_zero_texture.md) | fixed (bridge branch raylib-examples) | check_examples_xt: texture stand-ins answered 0x0, a divide threw | 28 Nov 2026 |
| [0031](0031_xtalk_py_parser_lets_through.md) | fixed (branch const-names) | xtalk_py: a parameter named `pI` runs in Python (silently = pi), LiveCode refuses it | 28 Nov 2026 |
| [0032](0032_xtalk_py_export_check_fails.md) | fixed (branch const-names) | xtalk_py: tools/export_check.py says DIFFERENT, on main too | 28 Nov 2026 |
| [0033](0033_golden_slot1_no_start.md) | open | xtalk_py: tools/golden.py could not start LiveCode copy slot 1 (slot 0 fine) | 28 Nov 2026 |
| [0034](0034_python_window_blendlevel_linesize0.md) | half fixed (xtalk_py branch effect-pixels) | xtalk_py: Python window ignored blendLevel and drew a border at lineSize 0 (graphics, images fixed; buttons, fields, groups open) | 28 Nov 2026 |
| [0035](0035_xtalk_py_unknown_constants.md) | fixed 22 Dec (xtalk_py python-tickets) | xtalk_py: 19 LiveCode constants (arrow, infinity, endoffile, scrollbarfactor...) may read differently in Python | 28 Nov 2026 |
| [0036](0036_xtpy_key_tap_shorter_than_game_step.md) | workaround | xtpy: a `key` tap (one 16 ms frame) can fall between two 33 ms game steps: games that poll the keysDown miss it | 29 Nov 2026 |
| [0037](0037_xtalk_py_script_local_declared_below.md) | fixed 22 Dec (xtalk_py python-tickets) | xtalk_py shares a script local with handlers above its `local` line; LiveCode 9.6.3 does not (round-1 examples would have lost lights/dropdown state in LiveCode) | 30 Nov 2026 |
| [0038](0038_getfontdefault_new_handle_each_call.md) | fixed 22 Dec | xt3d_GetFontDefault() makes a new handle every call (two examples call it each frame) | 30 Nov 2026 |
| [0039](0039_xtalk_py_numtobyte_missing.md) | fixed (xtalk_py branch bridge-calls-5) | xtalk_py: numToByte / byteToNum were missing (round 5 builds pixels as bytes) | 30 Nov 2026 |
| [0040](0040_xtalk_py_char_range_builds_every_span.md) | fixed (xtalk_py branch bridge-calls-11) | xtalk_py: `char a to b` of an 8 MB text built a list of every character (spectrum example hung) | 2 Dec 2026 |
| [0041](0041_waittime_never_returns_without_window.md) | fixed 22 Dec | raylib's WaitTime never returns with no window open (lc-run test; a script would freeze LiveCode too) | 2 Dec 2026 |
| [0042](0042_textured_curve_divide_by_zero_once.md) | fixed 22 Dec (picture missing) | textures_textured_curve: divide by zero seen once in a hidden --all run (zero-length segment) | 2 Dec 2026 |
| [0043](0043_raylib_minimized_waits_in_enddrawing.md) | worked around | a minimized raylib window waits inside EndDrawing (would hold LiveCode); also: Windows raylib counts no touch points | 2 Dec 2026 |
| [0044](0044_script_local_not_shared_above_its_line.md) | fixed (bridge branch hardware-examples) | a handler above a `local` line does not share it: own xtExFrame in raylib examples (core_delta_time lost its frame rate); xtalk_py shares it either way | 2 Dec 2026 |
| [0045](0045_python_window_gif_first_frame_and_drawfps.md) | fixed 22 Dec (xtalk_py) | Python window shows only frame 1 of an animated GIF (frameCount etc. do nothing); hidden runs DrawFPS the real speed while GetFPS says 60 | 2 Dec 2026 |
| [0046](0046_python_slow_redraw_project_map.md) | faster 22 Dec (xtalk_py python-tickets) | Project Map draws at ~160 ms a frame in the Python engine (342 controls; hidden recording) | 3 Dec 2026 |
| [0047](0047_hidden_window_resize_draws_nothing.md) | worked around (LIB_GIF) | a hidden Python window that changes size draws nothing afterwards (Face Studio, energy editor black) | 3 Dec 2026 |
| [0048](0048_emitters_opencard_before_stage_group.md) | fixed | energy editor: openCard looks for group "Stage" before it is made (Python engine) | 3 Dec 2026 |
| [0049](0049_field_chunk_imagesource_not_drawn.md) | fixed | the imageSource of a char in a field is kept but not drawn (BitEditor's glyph pictures) | 3 Dec 2026 |
| [0050](0050_sound_editor_needs_lib_sfx_in_python.md) | noted 22 Dec: stays Windows only | the sound editor needs LIB_SFX (Windows only): not in the Python engine, not recorded (the AUDIO shell is) | 3 Dec 2026 |
| [0051](0051_oxt_beyond_default_colours_in_python.md) | fixed 22 Dec (xtalk_py python-tickets), waits for his look | Library, Comfy Games, BitEditor: OXT-Beyond default text colours without its dark mode in the Python window | 3 Dec 2026 |
| [0052](0052_t48_profiles_order_and_hunter_timing.md) | fixed | t48 LIB_INPUT: profiles in disk order (library), Hunter walk by luck (test stepped faster than time) | 3 Dec 2026 |
| [0053](0053_tools_open_hidden_in_runner.md) | closed 8 Dec (merged) | Sequential Runner: BitEditor and AUDIO open but never show: saved hidden, `open stack` does not show them | 7 Dec 2026 |
| [0054](0054_neon_traps_empty_is_zero_and_wsl_shader_path.md) | fixed | neon glow: `empty = 0` in the XT stand-in; shader files on \\wsl$ not read by the raylib DLL | 9 Dec 2026 |
| [0055](0055_xt_glow_off_stayed_for_next_game.md) | fixed (merged 10 Dec) | XT engine: one game's glow Off stayed Off in the next game of the session | 10 Dec 2026 |
| [0056](0056_python_delete_file_missing.md) | fixed (merged 10 Dec) | Python runtime: `delete file` was an error; hidden recordings read the person's own settings | 10 Dec 2026 |
| [0057](0057_games_survey_darker_for_a_while.md) | open | a games survey drew 16 games darker for a few minutes (xtalk_py; not a code change) | 12 Dec 2026 |
| [0058](0058_python_see_through_graphic_takes_clicks.md) | fixed 22 Dec (xtalk_py python-tickets) | the Python window lets a see-through graphic take the click, the real engines don't (hid the Energy Editor's dead menus) | 12 Dec 2026 |
| [0059](0059_unlock_messages_undoes_callers_lock.md) | fixed (merged 13 Dec) | `unlock messages` in a helper undoes the caller's lock: 70 times slower in the IDE | 13 Dec 2026 |
| [0060](0060_gif_filename_from_wsl_slow.md) | worked round (menu-maker-6) | `set the filename` of a GIF from \\wsl$ takes 1.7 to 14 s in OXT-Beyond on Windows; read the bytes instead | 14 Dec 2026 |
| [0061](0061_raylib_gif_reader_crashes_on_optimized_gifs.md) | worked round (game-list-xray) | `xt3d_LoadImageAnim` closes the program on some optimized GIFs (Antack frames 1-10); xRay plays only whole-picture copies (small_gifs.py --xray) | 15 Dec 2026 |
| [0062](0062_oxt_beyond_no_script_parsing_errors.md) | worked round (menu-script) | OXT-Beyond's `the scriptParsingErrors` is empty (LiveCode 9.6.3 has 584 lines): words from LIB_SCREENS/default/script_errors.txt | 15 Dec 2026 |
| [0063](0063_glow_setting_never_reached_drawn_lines.md) | fixed, merged 18 Dec | The Glow setting never reached the lines the Game Player draws | 18 Dec 2026 |
| [0064](0064_python_window_effects_stray_lines_and_no_pause_menu.md) | pause menu fixed, stray lines no longer seen (xtalk_py) | Game Player in the Python window: stray lines with effects; no pause menu (`the fontNames`) | 18 Dec 2026 |
| [0065](0065_t34_t36_camera_reset.md) | fixed (22 Dec) | OXT-BEYOND t33 to t36 stop at a missing Camera.Reset: cause found (the tests lack the new names), one-line fix in the ticket | 18 Dec 2026 |
| [0066](0066_python_window_created_stack_not_deleted.md) | fixed (xtalk_py) | Python window: a stack made by a script cannot be deleted; each drawing script leaves one behind | 19 Dec 2026 |
| [0067](0067_page_file_line_height_and_txt_refused.md) | fixed (merged 20 Dec) | A page file's own line height was lost; the Maker refused menu files (.txt) as pages | 20 Dec 2026 |
| [0068](0068_python_no_windowboundingrect.md) | fixed (xtalk_py window-bounding-rect, not merged) | the Python window does not know `the windowBoundingRect` (Canyon, Entity Editor) | 20 Dec 2026 |
| [0069](0069_graphic_too_many_points.md) | fixed (merged 21 Dec) | a game stops when one colour has more than 65535 points (DotMaze, a detailed shape on every dot) | 21 Dec 2026 |
| [0070](0070_new_window_ends_game_under_menu.md) | workaround | A window made while a game plays under the Menu Screen Maker ends that game (seen in a test) | 21 Dec 2026 |
| [0071](0071_overlay_click_also_fires_polled_mouse.md) | open | A click on an overlay line in the Game Player also fires in a game that reads the mouse button itself (Squad Buggy) | 21 Dec 2026 |
| [0072](0072_t56_stack_removed.md) | closed 22 Dec (retired) | t56 throws: the old GUI stack it opens was removed on 22 Nov | 21 Dec 2026 |
| [0073](0073_lag_file_written_twice.md) | open | The mouse lag test's file holds its lines twice (one of the owner's runs) | 22 Dec 2026 |
| [0074](0074_shell_empty_after_deleting_hunter_player.md) | open | OXT-Beyond headless: after Hunter's Game Player stack is deleted, shell() gives nothing (t48 last check fails) | 22 Dec 2026 |
| [0075](0075_python_catch_error_text.md) | open | Python engine: a `catch` gets Python's own words, not LiveCode's numbered error lines (t104) | 22 Dec 2026 |
| [0076](0076_vibecode3d_core_does_not_compile.md) | fixed 22 Dec | LIB_ig3d Vibecode3D_core does not compile (`the stacks in use`, 2 lines): t85 fails; the owner's file, his call | 22 Dec 2026 |
| [0077](0077_contract_words_stale_function_message_row.md) | open | contract words stale; make_names.py reads `function Game.OnSetting` as a word "function" | 22 Dec 2026 |
| [0078](0078_xray_menu_glow_never_painted.md) | fixed + made soft (bridge xray-bench-all) | xRay: pause screen and title card black on black: the bench never painted a text line's glow | 22 Dec 2026 |
| [0079](0079_gamebench_started_second_bench.md) | fixed (bridge xray-bench-all) | tools/gamebench started a second games bench while one was busy | 22 Dec 2026 |
| [0080](0080_greyed_menu_lines_invisible.md) | fixed (LIB_SCREENS xray-bench-all) | greyed menu lines invisible in the keepsake look (black grey on black) | 22 Dec 2026 |
| [0081](0081_xray_bench_stalls_once.md) | closed (the owner used the window) | xRay games bench gave no answer for 25-80 s twice in tg-03 (not reproduced) | 22 Dec 2026 |
| [0082](0082_robot_plays_write_real_documents.md) | lines removed; cause open | test plays in the games bench write play_record.txt + last.state in his real Documents | 22 Dec 2026 |
| [0083](0083_t24_squad_buggy_flaky_under_load.md) | open | t24 Squad Buggy bomber check failed once under load; passes alone | 22 Dec 2026 |
| [0084](0084_text_into_picture_crashes.md) | fixed 22 Dec | xt3d: text drawn into a picture crashes the IDE when the font is missing or the size 0 or tiny | 22 Dec 2026 |
| [0085](0085_t76_eagle_speed_check_under_load.md) | open | t76 Eagle Dive speed check fails (25.1 ms) with 10 test parts at once; alone 14.5 ms | 22 Dec 2026 |
| [0086](0086_python_small_gaps_dec22.md) | 1, 2, 3 fixed 23 Dec (tg-09); 4, 5, 6 open | Python window: a polygon's rect does not grow by its line; no `group` command; the star sign draws as "?"; xbDrawGame runs its slower version | 22 Dec 2026 |
| [0087](0087_hidden_play_check_showed_windows.md) | fixed 22 Dec (xtalk_py examples-review) | the hidden play check of a raylib example showed its window (every example un-hides itself) | 22 Dec 2026 |
| [0088](0088_python_number_heavy_loops_slow.md) | open | Python engine: loops that pass many numbers to the bridge are slow (waving cubes 17 fps, screen buffer 22, 3D text 30) | 22 Dec 2026 |
| [0089](0089_python_held_mouse_jumps_wslg.md) | fixed 22 Dec (xtalk_py examples-review), he played it: ok | raylib examples in the Python window: the held mouse makes the camera jump and spin (18 examples) | 22 Dec 2026 |
| [0090](0090_python_hidden_pointer_still_shown.md) | worked around 22 Dec: the examples play by Windows' own Python (V:), where it hides | raylib examples in the Python window: the hidden pointer is still shown | 22 Dec 2026 |
| [0091](0091_xray_camera_swings_at_start.md) | fixed 22 Dec, PUBLISHED in raylib-xtalk 0.2.1; he played it: right | raylib-xtalk: the camera swings away, towards the mouse, when an example starts (in the published 0.1.0 and 0.2.0) | 22 Dec 2026 |
| [0092](0092_python_windows_writes_go_to_elsewhere.md) | fixed 22 Dec (xtalk_py examples-review) | Python on Windows: a file saved inside the play folder went to a folder deeper down (the recorded GIF) | 22 Dec 2026 |
| [0093](0093_python_groups_do_not_refit.md) | fixed 24 Dec | Python window: a group does not fit itself again round its controls when one moves | 23 Dec 2026 |
| [0094](0094_python_copies_arrays_when_passed.md) | mostly fixed 24 Dec, open | Python engine: an array is copied whole when handed to a function (BitEditor opens in 1.6 s now, a click 0.6 s) | 23 Dec 2026 |
| [0095](0095_python_apps_glow_fullscreen_sound.md) | open | Python window: the glow panel changes nothing, Full screen does not fill the screen, no sound | 23 Dec 2026 |
| [0096](0096_python_entity_editor_takes_the_window.md) | open | Python window: the Entity Editor takes over the whole game window | 23 Dec 2026 |
| [0097](0097_city_editor_exe_reads_the_owners_folder.md) | set aside | The published CityEditor.exe runs the owner's own projects folder; fails on any other PC | 23 Dec 2026 |
| [0098](0098_scriptblocks_window_half_built.md) | set aside | ScriptBlocks stops while building its window (true/false times 40) | 23 Dec 2026 |
| [0099](0099_script_launcher_has_no_ask_dialog.md) | fixed in the downloads; open in LIB_DEV's own .exe | `ask` shows no box in Script_Launcher.exe and answers with its own raw request | 23 Dec 2026 |
| [0100](0100_python_energy_editor_speed_and_port.md) | open | Python window: the Energy Editor runs at 20 to 45 frames a second; its AI port can not start | 24 Dec 2026 |
| [0101](0101_t101_speed_check_under_load.md) | known | t101 in the Python engine: "a step under 33 ms" fails when six test sets run at once, passes alone | 24 Dec 2026 |
| [0102](0102_bit_editor_list_and_filter_in_python.md) | fixed, merged 24 Dec | Python window: BitEditor's list ignores clicks, the Filter seems to empty it (click words and field scroll) | 24 Dec 2026 |
| [0103](0103_floating_windows_in_python_and_invisible_pack_window.md) | fixed, merged 24 Dec | BitEditor's Pack window was invisible in every engine; Python had no floating windows | 24 Dec 2026 |
| [0104](0104_face_studio_millions_of_lines.md) | fixed, merged 24 Dec | the Face Studio kept a processor core busy while the mouse moved: every line sent one by one (not the Glow) | 24 Dec 2026 |
| [0105](0105_bit_editor_painting_misses_in_python.md) | open | Python window: BitEditor paints now and then, only left to right, in all tabs | 24 Dec 2026 |
| [0106](0106_bit_editor_ghost_shows_no_glyph.md) | open | BitEditor: the ghost shows no glyph | 24 Dec 2026 |
| [0107](0107_bit_editor_extrusions_have_no_bottom.md) | open | BitEditor: extrusions have no bottom, so hidden lines hide too much | 24 Dec 2026 |
| [0108](0108_bigball_rain_test_sometimes_stops.md) | open | the Big Ball rain test fails now and then (random places?), passes alone | 24 Dec 2026 |
| [0109](0109_answer_unseen_in_oxt_built_programs.md) | fixed | a program built in OXT-Beyond quits instead of showing its message (Answer Dialog marked open) | 25 Dec 2026 |
| [0110](0110_oxt_built_player_crashes_on_close.md) | fixed | a game player built in OXT-Beyond crashes as it closes (quit inside closeStack) | 25 Dec 2026 |
| [0111](0111_first_test_after_cold_start_is_blank.md) | fixed | the first `lcmcp run -` after a cold start ran nothing and said it was fine (stdin swallowed by Windows programs) | 27 Dec 2026 |
| [0112](0112_harvest_lost_names_in_nested_arrays.md) | fixed | XTJSON harvests lost the names inside nested arrays (older harvests may have empty names) | 27 Dec 2026 |
| [0113](0113_shell_quotes_differ_in_oxt.md) | fixed | Comfy Games: "Make a new one" fails in a program built with OXT-Beyond (its shell adds the outer quotes itself); still in the public zip 0.9.1 | 28 Dec 2026 |
| [0114](0114_make_a_new_one_leaves_python_cache.md) | fixed | "Make a new one" leaves Python cache files in the program folder; the uninstaller leaves them there | 28 Dec 2026 |
| [0115](0115_ai_port_eval_line_end.md) | fixed | AI port: /eval refuses an expression with a line end after it | 28 Dec 2026 |
| [0116](0116_make_a_new_one_fails_on_the_laptop.md) | open, cause found | Installed Comfy Games: "Make a new one" fails for Squad, Toss and Photon (the original games are not where it looks) | 28 Dec 2026 |
| [0117](0117_own_apps_test_is_slow.md) | workaround | "Our apps in Python" (test_own_apps) goes over its 5 minutes in a full test run; it has 10 now | 29 Dec 2026 |
| [0118](0118_library_return_key.md) | fixed (branch) | The Library: Return starts nothing; arrows move the line but not the choice; Control-C copies nothing | 29 Dec 2026 |
| [0119](0119_socket_test_hangs_in_a_full_run.md) | open, seen once | t06b_socket hangs in a full test run, passes alone | 29 Dec 2026 |
| [0120](0120_full_run_stops_when_standalone_is_slow.md) | open, workaround `--no-mcp` | The full test run stops at its start when LIB_MCP's standalone is slow to answer | 29 Dec 2026 |
| [0121](0121_web_sound_check_relative_path.md) | open (the check only) | LIB_WEB's sound check says 0 games have sound when given a relative path; the games are fine | 29 Dec 2026 |
| [0122](0122_tube_locked_by_its_comment_question.md) | fixed in the Tube; open in the other boards (tb-02) | The Priority Tube freezes on "Leave comment...": the question window locks it | 31 Dec 2026 |
| [0123](0123_game_player_kit_gem_on_the_ship.md) | fixed on LIB_DEV branch `kit-gem-start`, not merged | The Game Player kit's sample game sometimes starts with a gem already taken: its test fails by chance | 1 Jan 2027 |
