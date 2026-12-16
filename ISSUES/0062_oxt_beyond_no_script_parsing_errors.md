# 0062: OXT-Beyond's `the scriptParsingErrors` is empty

**Status**: worked round (15 Dec 2026, LIB_SCREENS branch menu-script, tube s1-14)

**What was seen**: setting a script with a mistake gives `the result` as "code,line,character,token" lines in both engines
(e.g. `302,2,7,intoo`), but the words for the code come from `the scriptParsingErrors`, which is 584 lines in LiveCode 9.6.3
and EMPTY in OXT-Beyond 0.2.7 (engine 9.7.1-BeyondEngine). The codes are the same in both (302, 190, 167, 41, 268 tried).

**Worked round**: `LIB_SCREENS/default/script_errors.txt` = LiveCode 9.6.3's list, line N = code N; `Screens.ScriptWords` uses the
engine's own list when it has one, else that file, else "a mistake (the engine's number N)". The installer (vibeinstall.py) does not
copy the file: installed games get the number only (they don't show the words; the Maker does, from LIB_SCREENS).

Also met: a handler written twice in one script gives no error (the first one runs); `Screens.ScriptMistake` says so itself.
Noted for Seth in OXT-BEYOND/Keep_Notes_for_Seth_Morrow_Here.txt.
