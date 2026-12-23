# 0046: Project Map draws at about 160 ms a frame in the Python engine (hidden recording)

**Status**: faster 22 Dec (xtalk_py python-tickets)

**What we saw** (3 Dec 2026, LIB_GIF f1-08, recording Project Map hidden from a fresh harvest)
- `ms a frame` median 155-166 ms over 1200 frames (Priority Tube, recorded beside it: 16.6 ms). The board has 342
  controls (176 chips, 107 lines, 49 parts). The recorder draws the whole card every frame (`View.draw_card`);
  a shown window draws a cached picture while nothing happens (`draw_cached_card`), so a real window may be fine
  at rest and slow only while panning or zooming (pmDraw moves every control).
- The GIF is not affected: game time is 1/60 s a frame whatever the drawing costs.

**Cause**: not looked into. Candidates: per-control text measuring and font lookups in draw_card; 107 line graphics.

**Fix / workaround**: none yet. To measure: time draw_card on the Project Map harvest (LIB_GIF records it: settings/tools.txt).

**Log**
- 3 Dec 2026: opened (Opus).
- 22 Dec 2026 (tg-07): Quiet machine: a still board 53 -> 34 ms a frame, a pan (script + drawing) 122 -> 75 ms, the pictures the same to the pixel (but for the scrollbar's dark strip, which is 0051). Property answers and names are remembered until something changes. The rest is raylib drawing 255 fields one by one, each with its own clipping. (The 160 ms of 3 Dec: an older engine, a busy machine.)
