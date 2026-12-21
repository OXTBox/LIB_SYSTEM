# 0071: a click on a game's overlay also fires in a game that reads the mouse button itself

**Status**: open (21 Dec 2026)

**What happens**: in the Game Player an overlay line keeps the click from `Game.OnClick`, but Squad Buggy asks `the mouse is "down"` itself, so its gun
fires too. Read in the script, not seen in a window. Under the Menu Screen Maker it does not happen: there those words are replaced in the game's script.

**Fix**: none yet. A game could ask the engine for the button instead, and the player answer for it.

**Log**
- 21 Dec 2026: noted while building s1-31.
