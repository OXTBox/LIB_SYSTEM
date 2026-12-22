# 0072: t56 (Hiding in the old GUI stack's Settings) throws: its stack was removed

**Status**: open (21 Dec 2026)

**What happens**: OXT-BEYOND/tests/t56_cull_settings.txt opens Vibecode3D/VIBECODE3D_GUI_v1_LIB_LLM_11152026.livecode and throws
(91,12,5) on both engines, on main too. That stack was removed on the owner's word on 22 Nov ("deleted, it's a very old build now",
Vibecode3D commit f661ab6). Not ISSUES 0011 (that one is the stand-in engine without the Rename Day names).

**Fix**: none yet. Either point t56 at the stack that has the HIDING tab now, or retire the test (the Screen page's Hiding line
is tested by the bridge's hiding_menu_bench_headless.txt and LIB_SCREENS' option-page tests). The owner's call.

**Log**
- 21 Dec 2026: found while running the old Hiding tests for hl-01.
