# 0100: the Energy Editor in the Python window: speed, and no AI port

**Status**: open

**What we saw** (24 Dec 2026, em-01, hidden window, no frame limit)
1. A frame takes 22 ms with nothing fired. Mean while a power flies: fire ball 52 ms, sound wave 45, plasma beam 45, fire beam 44, fire burst 43,
   fire wave 43, plasma wave 43, heat wave 42, ball lightning 42, plasma ball 39, chain lightning 36, photon burst 34, photon beam 32, photon blast 28,
   lightning strike 28, photon bit 28, static shock 21. The duel (two bots, 20 seconds): 50 ms mean, 100 at worst.
2. Help > AI port: "could not listen on port 8773: no sockets in the Python runtime". The editor goes on.

**Cause**: 1: two thirds of a frame is the script itself, translated to Python (Emit.Step, Emit.Displace, EmitStepDots), one third the drawing.
No single slow place. 2: `accept connections` was never built.

**Fix / workaround**: none yet. 1: fast versions of Emit.Displace and EmitStepDots, the way the games' engine has them (xtalk/native).

**Log**
- 24 Dec 2026: opened (Opus).
