# 0105: BitEditor in the Python window: painting works now and then, only left to right

**Status**: OPEN, not looked into. Waits for the "3DBitEditor Ground-Up Rework Plan" (tube be-05).

**What we saw** (owner, 24 Dec): painting in the Cells tab "works sporadically and only left to right", the same in the 1Bit tab. It "seems to rely on
selecting the first 'character' cell of the field to start painting glyphs"; "that problem persists in all tabs". Choosing the ramp and the height on the Slope tab seems to work.

**Where**: the Python window only. The owner: "this is a python issue, its not the same in livecode".

**Start there**: a real mouse drag in a real window, starting in the middle of the map, going right, left, up and down. Handlers: Ed.AnyDown, Ed.MapDown,
Ed.StrokeTick, Ed.MapCell (LIB_BIT/editor/livecode/editor_stack.livecodescript).

**Log**
- 24 Dec 2026: opened from the owner's play (Opus).
