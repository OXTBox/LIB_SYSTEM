# 0058: the Python window lets a see-through graphic take the click; the real engines don't

**Status**: fixed 22 Dec (xtalk_py python-tickets)

**What the owner saw** (12 Dec 2026): Power, Element, Form, View, Help at the top of the Energy Editor open no menus.

**Cause**: the titles were graphics with filled and opaque false, lineSize 0. In LiveCode 9.6.3 and in OXT-Beyond such a
graphic gets no click: `the controlAtLoc` of its middle, on its own words, is the bar behind it. The Python window gives the
click to the title, so the menus opened there and the recordings never showed the fault.

**Fix**: the titles are filled in the bar's own colour. Test OXT-BEYOND/tests/t85_popup_ink.txt (both engines).
Still to do: give the Python window the real rule (an unfilled graphic is hit only on its outline), then rerun the games
survey, because a game may lean on the wrong one.

**Rule for new stacks**: a clickable graphic is filled, or the card/stack finds it by its rect (Game Player's "...").

**Log**
- 12 Dec 2026: opened (Opus).
- 22 Dec 2026 (tg-07): Measured for every style and lineSize in both engines (xtalk_py/tests/hit_rule.txt + hit_rule_want.txt), and the Python window, within() and the new controlAtLoc follow it. A disabled control is passed through too. Only one unfilled graphic with a mouse script in 7,960 harvested scripts (Galactica, not ours).
