# 0005: t39 board test: two On Git or Not checks fail

**Status:** closed 22 Dec 2026 (stale test)
**Opened:** 18 Nov 2026 · **Area:** LIB_DEV boards (On Git or Not) / OXT-BEYOND/tests/t39_board_canvas.txt

## What we saw
t39 passes 87 of 89 checks. The two that fail are On Git or Not's "grey chip" and "ignored popup groups".
They fail the same way on LIB_MENU main, before the menu-folders change, so the menu work did not cause them.
Found by the helper doing the "Menu folders your way" bubble.

## Cause
Not looked at yet. Maybe the test still expects an older board, or the board changed.

## Fix
None yet.

## Closed 22 Dec 2026 (tg-02)
The test was stale, the board is right. The test asks for chip `LIB_GAMES#4`, but git_map.py remade map_data.txt
(18 Nov 07:25) with a loose-files chip at #4 (pink, 215,35,140), so the ignored chip (grey, TEMPLATES_DO_NOT_COMMIT
rule) is #5. t39 now finds LIB_GAMES's "ignored" chip by its kind in the map data. 89 of 89 pass.
