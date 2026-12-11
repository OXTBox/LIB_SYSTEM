# 0055: XT engine: one game's glow Off stayed Off in the next game

**Status**: fixed on branch `glow-per-game` (Vibecode3D, and the generated xRay engine), not merged

**What was seen** (10 Dec 2026, found by LIB_SCREENS t89 while building f1-07): game A's glow Off, then game B in
the same session: B's glow stayed off, though nothing was saved for B.

**Cause**: the engine's `sNeonUserOff` (and the other glow locals, a game's own `Neon.Glow false` too) live as long as
the engine library, and the Game Player only tells the engine about the glow when settings are saved.

**Fix**: `Neon.Reset`, called by `View.Init` at every game start, where the style is read fresh anyway. The host then
tells the saved glow as before.

**Checks**: t89 32 x 2, t88 25 x 2, t84_neon_reveal 17 x 2.
