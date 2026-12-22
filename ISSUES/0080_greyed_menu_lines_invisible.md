# 0080: greyed menu lines are invisible in the keepsake look

**Status:** fixed (LIB_SCREENS xray-bench-all, not merged)

**What we saw:** on the pause screen of a game without effects or a keys file, EFFECTS and CONTROLS do not show at all
(xRay bench; the same rule in the Game Player).

**Cause:** a greyed line has no shadow or glow, and its colour is `Screens.Greyed(color)`: grey of black letters on a black
background is black.

**Fix (when wanted):** a grey glow for greyed lines, or grey letters. His look, his word.

**Log:**
- 22 Dec 2026: seen in tg-03.
- 22 Dec 2026, owner: grey letters, no glow. Screens.Greyed: plain grey 110 when too close to a dark background; the bench takes back the neon pass (grey had come out white).
