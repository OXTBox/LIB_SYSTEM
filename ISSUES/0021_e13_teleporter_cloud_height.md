# 0021 E13 test: the teleporter lands the hero at y 265, the test wants 231

- State: closed 22 Dec 2026 (stale test: 265 is right)
- Where: LIB_EDITOR/tests/e13_test.sh line 9 of its output:
  `FAIL the teleporter sends the hero to a cloud: 15,4|y 265|... (wanted 15,4|y 231|path)`
- Same result with the lean-water-off change stashed, so the map (wizard_pool) or the walk rules moved
  since the test's number was written. Next: see whether 265 is the right cloud height now
  (wizard_pool's clouds) and update the test, or find what lifted the hero 34 hu.

Closed 22 Dec 2026 (tg-02): 265 is right. Cell 15,4 of wizard_pool has green 10, and since the green band
(18 Nov, LIB_BIT 736d59d, CELLMAP_V2.md 3b) a green block's top is 255 + green = 265 hu. LIB_EDITOR 75f4628
already moved e13_headless.txt to 265 but missed e13_test.sh. e13_test.sh now wants 265: PASS.
