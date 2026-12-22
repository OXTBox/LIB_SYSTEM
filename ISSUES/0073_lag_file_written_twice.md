# 0073 The mouse lag test's file holds its lines twice (open)

Seen 22 Dec 2026 in the owner's run (LiveCode 9.6.3, uDead_pause.txt over Canyon): lag_20261221_235340.txt has the header, the
row and the sum line, then all of them again. His other runs and the test t124 write them once. One click (FIRST LAG) and an end
without a second click: maybe the test was started twice, or the end came two ways. Not looked into (the owner closed s1-33).
Where: LIB_SCREENS/menu_maker/maker_script.livecodescript, Mk.LagStart / Mk.LagStop / Mk.LagWrite.
