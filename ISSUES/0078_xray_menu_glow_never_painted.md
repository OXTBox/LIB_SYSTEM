# 0078: xRay: the pause screen and title card were black on black (the glow was never painted)

**Status:** fixed, then made soft (bridge xray-bench-all, not merged)

**What we saw:** in the real xRay games bench (LiveCode + xt3d.dll) the pause screen showed only RESUME: no PAUSED, no other
lines, no hint. The scene the bench gets (Screens.MenuScene) was right.

**Cause:** the keepsake look (21 Dec) draws black letters by their glow; `xbPaintText` in the bench drew a text line's shadow
(item 4) but never its glow (item 5). Black on black. (Vector-letter `lines` rows already drew their glow.)

**Fix:** xbPaintText paints the glow as three rings of soft copies of the words (no wider than a fifth of the letters).
xbPaintMenu keeps a paint error (`xbPaintError()`) instead of losing it and skipping EndTextureMode. Trap met on the way:
reading `item 5 of pLine` after the itemDel went back to comma gives a wrong piece and a "type conversion error".

**Log:**
- 22 Dec 2026: found in tg-03's run of every game in the window; fixed, seen right (BatDuel, DeepDive, uDead, title card,
  GAMES list); run_all_tests 273/275 (the 2 others: 0074, 0075).
- 22 Dec 2026 (owner: "intense and ugly"): real bold font (mipmapped) + glow blurred in its own picture; the first try kept as the look hardglowglitchpixel (docs/looks).
