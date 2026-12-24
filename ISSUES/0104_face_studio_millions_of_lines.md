# 0104: the Face Studio seems to draw millions of lines after a while

**Status**: OPEN, not reproduced. fa-01 (the Face Studio in Python) is not merged while this is open.

**What we saw** (owner, 24 Dec): "i think face is drawing millions of lines after some time running and changing face things".

**Tried** (Python window, hidden): 144 random actions, then 96 more and 1500 frames at rest: 20 ms a frame and about 200 MB, as when fresh. Every setting at both of
its ends: 4,800 lines at most. No script errors. Not tried: OXT-Beyond over a long time, and a person's own order of clicks.

**A guess, not checked**: the settings are shared by all twelve small faces, so a dense look (ridges, halftone) with Glow is drawn twelve times.

**Needed from the owner**: which window (Python or OXT-Beyond), and which look and source were on.

**Log**
- 24 Dec 2026: opened (Opus).
