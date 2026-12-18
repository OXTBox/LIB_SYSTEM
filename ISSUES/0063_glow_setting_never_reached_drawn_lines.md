# 0063: the Glow setting did nothing in the Game Player

**Status**: fixed on branch effects-page (18 Dec 2026, LIB_DEV, tube ef-01), waits for the owner's look

**What was seen**: the owner, 16 Dec: no "effects" show in Vibecode3D windows. Glow ON at 200% changed nothing.

**Cause**: Neon.User sets the engine's view settings, and View.StyleGraphic puts them on the ENGINE's graphics. In the Game Player the
host draws: Player.Draw fills its own VB_n graphics, and View.Apply there restyles nothing. Measured: VB_1 with 389 lines, no outerGlow.

**Fix**: Player.Draw batches by colour and effects (VB_FX_n graphics); the user's Glow is one of them. Test LIB_SCREENS t113.

Also met: `if a then b` on one line followed by a line `else` gives the else to the inner if (compile error far below, at "end").
