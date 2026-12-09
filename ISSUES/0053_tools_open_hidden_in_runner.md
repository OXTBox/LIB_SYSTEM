# 0053: Sequential Runner: BitEditor and the AUDIO window open but never show

**Status**: closed: fixed and merged 8 Dec; both seen in real runs by the owner

**What was seen** (owner, 3 Dec 2026, tube k1-04): the runner opened both tools, no window came up, 0 recordings.

**Cause** (measured 7 Dec, OXT-Beyond and 9.6.3): `open stack` does not show a stack whose visible is false.
- BitEditor and AUDIO were made with `create invisible stack` and saved like that (visible false).
- The energy editor and Face Studio are script-only stacks: those always load hidden. Neither shows itself.
- The other nine tools in LIB_GIF/recipes are saved visible. The owner's guess (a missing `show`) was right.

**Fix**: the runner shows a tool that opened hidden (`SQ.ShowItem`), as its own launcher already did for the runner.
No tool file changed: AUDIO has to stay hidden when a game opens it. A tool that was open but hidden before the run is
hidden again after its turn. Also: AUDIO's close box only hides it, so the runner would have waited on a window
nobody sees; a tool that is hidden now counts as closed and ends the run.

**Checks**: t_sequential_runner 80/80 on both engines (the new ones failed before the fix); all 13 real tools show.

**Left**: LIB_BIT build_editor.livecodescript still saves BitEditor hidden (no `set the visible ... to true` before
`save`), so any other script that does a plain `open stack` on it gets no window.

**Log**
- 7 Dec 2026: cause measured and fixed (Opus).
- 7 Dec 2026, 21:45: owner's run: BitEditor recorded 3 times, GIFs made by the runner; AudioWindow opened, not recorded.
- 8 Dec 2026: owner saw the AUDIO window show; tools-show merged; closed.
