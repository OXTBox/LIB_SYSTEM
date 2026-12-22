# 0071: a click on a game's overlay also fires in a game that reads the mouse button itself

**Status**: open (21 Dec 2026)

**What happens**: in the Game Player an overlay line keeps the click from `Game.OnClick`, but Squad Buggy asks `the mouse is "down"` itself, so its gun
fires too. Read in the script, not seen in a window. Under the Menu Screen Maker it does not happen: there those words are replaced in the game's script.

**Fix**: none yet. A game could ask the engine for the button instead, and the player answer for it.

**Log**
- 21 Dec 2026: noted while building s1-31.
- 21 Dec 2026 evening, the owner in a real window: "Squad Buggy is shooting at everything even the overlay objects". A little lag between click and game update while snow falls, "not enough to ruin the experience at all though, at least not to me, some people are hypersensitive to FPS. so there's no bug there I think." Left open: the shooting is confirmed; whether to change it is the owner's call.
