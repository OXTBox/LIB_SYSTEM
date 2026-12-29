# 0119: t06b_socket hangs in a full test run

**Status**: open, seen once

**What we saw** (29 Dec 2026, run 1102): OXT-BEYOND/tests/t06b_socket.txt "over 300 s" in the full run; alone, minutes later, it passes at once.

**Cause**: not known. A guess: during that run Vibecode3D windows with their AI ports on (8771, 8772) were opened and closed on the same PC.

**Log**
- 29 Dec 2026: opened (Opus). If it hangs again with nothing else running, look for the cause.
