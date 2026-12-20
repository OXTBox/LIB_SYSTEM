# 0034 xtalk_py: the Python window ignored blendLevel and drew a border at lineSize 0 (28 Nov 2026)

**Status:** half fixed (xtalk_py branch effect-pixels): graphics done; buttons, fields, groups, images still open

**What we saw:** while measuring LiveCode's graphic effects (x1-09) the Python window's probe cards differed from
LiveCode's on every shape: a filled graphic with `lineSize 0` got a 1-pixel black border (`lineSize or 1` read
0 as "not set"), and a graphic with `blendLevel 50` drew at full strength with its shadow showing under it.
LiveCode draws no border at lineSize 0, and draws an object with its effects as ONE translucent layer.

**His stacks:** 61 graphics with lineSize 0 (GAD_WORKING 53); 34 objects with a blendLevel (OLD_VIBECODE3D_GUI_v1
20 graphics, 3 groups, 1 button; GAD_WORKING 3 buttons, 3 scrollbars, 1 field; NeonArcade 2; LightCycles3 1),
9 of them with an effect.

**Fixed (graphics):** view.py draw_graphic (no border at lineSize 0; fill and line alpha times 1 - blendLevel/100),
effects.py (the effect colours too; glow.fs knocks the glow / shadow out under the object). Checked against
LiveCode's pictures (tests/test_effects.py, cells ds_ko0 / ds_ko1).

**Measured:** lineSize 0 on a filled rectangle and a filled oval (no border in LiveCode). His 61 lineSize-0 graphics:
52 filled ovals, 4 unfilled rectangles, 2 filled text, 2 filled + 1 unfilled polygons; the unfilled ones and polygons
are not measured (the fix applies to every style).

**Open:**
- blendLevel on buttons, fields, scrollbars, groups and images (not drawn translucent yet). Matters for the old GUI
  keepsake that LIB_SCREENS (s1-01) builds from.
- A polygon with NO points (NeonArcade's "Click Here To Start": filled, label only) is drawn by the Python window
  as a diagonal line across its rect when it has a border; LiveCode draws nothing there (to measure). With
  lineSize 0 it no longer shows; that line, glowing, was the cyan smear across NeonArcade's top.

**20 Dec (tube s1-19):** images follow blendLevel; a polygon with no points draws nothing. Still open: buttons, fields, scrollbars, groups.
