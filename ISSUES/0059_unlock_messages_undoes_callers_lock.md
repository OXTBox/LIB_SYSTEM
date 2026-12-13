# 0059: "unlock messages" in a helper undoes the caller's lock: 70 times slower in the IDE

**Status**: fixed in LIB_SCREENS `menu-maker-1` (13 Dec 2026, not merged); the same pattern stands elsewhere, harmless so far

**What was seen**: every change in the Menu Screen Maker took 215 ms in OXT-Beyond's IDE; with no window nothing showed.

**Cause**: the builder did `lock messages`, then called a helper that did `lock messages ... unlock messages`. The inner
unlock ends the outer lock, so every button made after it told the IDE (11 ms a button instead of 0.15).

**Fix**: a helper puts the state back instead: `put the lockMessages into tWas`, `set the lockMessages to true`, ...,
`set the lockMessages to tWas`. Now 3 ms. Test: LIB_SCREENS t90, "the caller's lock messages stays locked".

**Left alone**: `Screens.HidePause` has the same pattern, but `Screens.ShowPause` calls it before its own lock, so nothing is
slower. Change it when that code is next worked on.

**Log**
- 13 Dec 2026: opened and fixed (Opus).
