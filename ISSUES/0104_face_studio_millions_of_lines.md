# 0104: the Face Studio seems to draw millions of lines after a while

**Status**: cause found, fixed on branch face-studio-python (xtalk_py); waits for the owner's look in a real window.

**What we saw** (owner, 24 Dec): "i think face is drawing millions of lines after some time running and changing face things".

**Tried** (Python window, hidden): 144 random actions, then 96 more and 1500 frames at rest: 20 ms a frame and about 200 MB, as when fresh. Every setting at both of
its ends: 4,800 lines at most. No script errors. Not tried: OXT-Beyond over a long time, and a person's own order of clicks.

**A guess, not checked**: the settings are shared by all twelve small faces, so a dense look (ridges, halftone) with Glow is drawn twelve times.

**The owner's answer** (24 Dec, night): the Python window, with the Glow effect on: very slow, and the PC's fans ran. To be run again together in the morning.

**Start there**: Glow on, in a real window on the owner's screen. My checks ran in a hidden window and counted lines and script time, so what the glow costs
the graphics side (and whether it is redrawn while nothing changes) was not measured.

**Cause** (24 Dec, measured on the owner's open window): not the Glow (0 to 4 ms a frame), and nothing piles up. With hands off the window takes 0% of the processor;
while the mouse moves over it, about 87% of a core. Every such frame sent all lines again, one Python call each: about 3,500 of them are the strip of twelve small faces.

**Fix**: draw_lines in xtalk/stack/view.py: a graphic's lines go in one call, their corners are kept until the points change. A frame: 23 to 10 ms of processor time;
24 pictures (every look, two line widths, Glow on) the same to the pixel, but for the "ms" number the app itself writes.

**Not changed**: dragging a slider still redraws the face and the strip in steps (script time, see the hand-off); a moving mouse still draws the whole card again.

**Log**
- 24 Dec 2026: opened (Opus).
- 24 Dec 2026, night: the owner's answer added; Glow is the suspect.
- 24 Dec 2026, evening: cause found and fixed on the branch; the full test list passes. The owner has not tried it yet.
