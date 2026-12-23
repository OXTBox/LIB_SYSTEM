# 0088: Python engine: loops that pass many numbers to the bridge are slow

- **Status:** open
- **Found:** 22 Dec 2026, Claude (tg-08), three raylib examples timed alone, hidden, on the graphics card

| Example | a frame | why |
|---|---|---|
| models / models_waving_cubes | 58 ms (17 a second) | 3375 DrawCube calls of 10 numbers each |
| textures / textures_screen_buffer | 44 ms (22) | its own update loop over the picture's cells |
| text / text_3d_drawing | 32 ms (30) | a quad worked out for every letter |

**Cause (profiled):** the drawing is small (EndDrawing about 4% of the time). The most time goes to numbers turned into xTalk text and back
(values.fmt_num, numstr, to_num: 830,000 times in 41 frames of waving cubes).

**Idea:** keep a computed number as a number until something asks for its text; needs care, xTalk rounds to 6 decimals when it does.

**23 Dec, the owner's play (session 5), textures_bunnymark on V: by Windows' Python:** 14 frames a second over the whole run (364 frames, 27 s; median
31 ms, slowest tenth from 158 ms), up to roughly 6000 bunnies by his eye; he stopped because the laptop fans sped up. That is roughly 26
microseconds a bunny a frame (move + draw), so about 600 bunnies at 60 a second (reckoned from his run, not measured by count).
A good test case for this ticket: every bunny is a few array reads and one xt3d_DrawTexture call.
