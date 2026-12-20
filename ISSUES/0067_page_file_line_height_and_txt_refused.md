# 0067: a page file's own line height was lost; the Maker refused menu files as pages

**Status**: fixed, merged 20 Dec (was branch ready-screens, 20 Dec 2026, LIB_SCREENS, tube s1-18)

**What was seen**: found while building the ready-made screens, not reported by anyone.

**Cause**: Screens.PageLook copied the line "line height" under that name, but the menu keeps it as ["height"]. Mk.PageChosen took only
stacks and scripts, from before pages were text files (s1-17).

**Fix**: PageLook copies it as ["height"]; "Choose a file..." takes a .txt that is a menu file. Tests LIB_SCREENS t114, t96.
