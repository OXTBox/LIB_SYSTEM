# 0106: BitEditor: the ghost shows no glyph

**Status**: OPEN, not looked into. Waits for the "3DBitEditor Ground-Up Rework Plan" (tube be-05).

**What we saw** (owner, 24 Dec): "the glyph does not show in the ghost". Meant to show: the selected glyph in yellow, in a thin box, on the cell a click would paint (View > Ghost).

**Where**: seen while trying the Python window. Whether OXT-Beyond or LiveCode does it too was not said, and not checked.

**Start there**: Ed.MakeGhost and Ed.GhostMove (LIB_BIT/editor/livecode/editor_stack.livecodescript): the image "Ghost" gets its imageData and its blendLevel there.

**Also**: the menu's name says little. Offered on 24 Dec, not decided: "Paint Preview", with a tick at the current choice.

**Log**
- 24 Dec 2026: opened from the owner's play (Opus).
