# 0065: OXT-BEYOND tests t34 and t36 stop at Camera.Reset

**Status**: fixed 22 Dec 2026: the ticket's one line put into t33, t34, t35 and t36 (after the stand-ins); all four pass in both engines

t34_buildings and t36_deaddays throw "573, Camera.Reset" (no such handler) in both engines, the same with main's Game Player and the one
of branch effects-page. Not looked into; worth doing before hl-01 (DeadDays is on its list).

**Cause found (18 Dec 2026, evening)**: the tests, not the games. t33, t34, t35 and t36 load LIB_GAMES/tools/engine_stubs.livecodescript alone;
Camera.Reset is one of the Rename Day names, which are in LIB_ig3d/livecode/contract_aliases.livecodescript. Not the older engine on V:
(tried: the same with the project's engine).
Fix, tried on copies, all four pass in both engines; after the line that puts engine_stubs into tStub:
`put return & textDecode(url ("binfile:/home/igame3d/projects/LIB_ig3d/livecode/contract_aliases.livecodescript"), "UTF-8") after tStub`
Not yet put into the tests themselves.
