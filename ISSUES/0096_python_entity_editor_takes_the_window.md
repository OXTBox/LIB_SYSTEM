# 0096: Python window: the Entity Editor takes over the whole game window

**Status**: open

**What the owner saw** (game note of 23 Dec 2026, 03:49, ComfyPhoton542874626): "the entity editor takes over the whole game window instead of being
it's own window".

**Cause**: the Python runtime has one window: a second stack that opens is shown in the place of the first. A real cure is a second window
(raylib has one a process) or drawing the second stack over the game in a frame of its own.

**Log**
- 23 Dec 2026: opened (Opus) from the owner's notes.
