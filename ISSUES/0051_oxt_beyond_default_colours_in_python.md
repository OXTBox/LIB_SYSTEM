# 0051: stacks that lean on OXT-Beyond's default colours look wrong in the Python window

**Status**: fixed 22 Dec (xtalk_py python-tickets), waits for his look

**What he saw** (3 Dec 2026, GIF_TOOLS_12_03_2026-0002): the Vibecode3D Library, Comfy Games and BitEditor take
OXT-Beyond's default menu and field text colours (foregroundColor) in the Python window, but not the rest of its
dark mode, so their GIFs do not look as they do in OXT-Beyond.

**Fix / workaround**: measure OXT-Beyond's dark-mode defaults (back, fore, border, hilite colours of a stack,
field, button and menu with nothing set) and give the Python window the same inherited set; or colour these
stacks fully (template colours before create, LIB_ALPHA). Then record them again (tube f1-14, by hand).

**Log**
- 3 Dec 2026: opened from his look at the tools log (Opus).
- 8 Dec 2026: m1-01 (LIB_MENU branch menu-contrast) adds `Menu.CheckPopups(stack)`: it lists menu buttons whose text may not read, and counts colours nothing in the stack sets as unknown. Thrmnlra's `xbMenu` (black text, no paper of its own) was first flagged, but it follows the menu trigger rule, so the check now calls that "theme" and lets it be. Open question for the owner: does a hidden popup's list draw on the system menu paper or on the stack's colour in OXT-Beyond on Windows? (Opus)
- 9 Dec 2026: the owner answered: in OXT-Beyond a menu's list is always the system's white menu; stack and button backgroundColor never reach it, only the text colour (own or inherited). A popup is a stack shown as a menu. Menu.CheckPopups now measures the text against white (stack menus: their own colours). For the Python window this means: its menus should be drawn white with the button's text colour, not in OXT_DARK (Opus).
- 12 Dec 2026: the owner's rule replaces the 9 Dec line: a popup's background is not ours to set; its text is black in LiveCode and white in OXT-Beyond. LIB_MENU `Menu.Ink()` answers it, and `Menu.CheckPopups` is gone; merged 12 Dec (Opus).
- 22 Dec 2026 (tg-07): Cause: these fields HAVE a dark colour of their own, saved under the name backColor, and the window looked for backgroundColor only. Also OXT-Beyond's dark scrollbar and default field (pixels measured there) for .oxtstack files and the names in xtalk_py/data/oxt_stacks.txt. It reaches further than the three apps: the sound window's fields are dark again too, the boards and HOWTO get a dark scrollbar strip, and in light stacks a standard button without its own colour is 225 grey (was 240, the card's), as measured. Compared old against new in 8 apps and a sample of old harvests: no other difference. Pictures: LIB_LLMOUT/tg-07_pictures.
