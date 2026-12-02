# 0044: a handler above a script's `local` line does not share that local (own xtExFrame in the raylib examples)

**Status:** fixed in `tools/make_example_xt.py` (branch `hardware-examples` of xt3D_Raylib_Livecode_Bridge)

**What we measured (LiveCode 9.6.3 server, 2 Dec 2026):** a script with `on setAbove / put 42 into sX / end setAbove`,
then `local sX`, then `function getBelow / return sX`: after setAbove, getBelow() answers empty. The handler above the
`local` line used its own variable. (The same rule was already noted for `_lights.xtinc` on 30 Nov.)

**Where it bit:** `make_example_xt.py` put a part's own `xtExFrame` into the shared loop section, ABOVE the part's
`local` line. core / core_delta_time's frame read `sFrameMS` there: in LiveCode it was always empty (`send ... in
empty milliseconds`), so its frame-rate choice never reached the timer. core / core_custom_frame_control (new) would
have lost its delta time and target fps the same way. core / core_window_should_close's frame reads only the loop's
own `sRunning` (declared above it): not affected.

**Fix:** an example's own `xtExFrame` now stays below its part (the loop section keeps a one-line pointer).
core_delta_time and core_window_should_close regenerated: only the handler's place changed (diffed).

**Also:** the Python engine (xtalk_py) shares the local either way, so the hidden runs could not see this. A
difference from LiveCode worth a test in xtalk_py later (not changed here).

**Log:**
- 2 Dec 2026: found while building core_custom_frame_control (x1-16); measured on the 9.6.3 server; generator fixed.
