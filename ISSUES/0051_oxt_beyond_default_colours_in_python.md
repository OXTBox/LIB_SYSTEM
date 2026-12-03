# 0051: stacks that lean on OXT-Beyond's default colours look wrong in the Python window

**Status**: open (for x1-20)

**What he saw** (3 Dec 2026, GIF_TOOLS_12_03_2026-0002): the Vibecode3D Library, Comfy Games and BitEditor take
OXT-Beyond's default menu and field text colours (foregroundColor) in the Python window, but not the rest of its
dark mode, so their GIFs do not look as they do in OXT-Beyond.

**Fix / workaround**: measure OXT-Beyond's dark-mode defaults (back, fore, border, hilite colours of a stack,
field, button and menu with nothing set) and give the Python window the same inherited set; or colour these
stacks fully (template colours before create, LIB_ALPHA). Then record them again (tube f1-14, by hand).

**Log**
- 3 Dec 2026: opened from his look at the tools log (Opus).
