# 0082: test plays in the games bench write to the owner's real Documents

**Status:** lines removed on his word; the cause stays open

**What we saw:** tg-03's 75 robot plays in the xRay games bench wrote 171 lines (start/quit, player "OWNER", xRay) to
Documents/My Games/Vibecode3D/play_record.txt and a new last.state for all 67 games (his own last states replaced; nothing
reads last.state yet).

**Cause:** the bench, like the Game Player, records every play (Loading.Record). Same kind as the Linux-home writes of tg-01.

**Fix (when wanted):** a test flag the runner sets (no record, no state), or a test Documents folder for runs; and his
word on taking the 171 lines out of play_record.txt (all dated 2026-12-22 3-4 AM, engine xRay).

**Log:**
- 22 Dec 2026: found after tg-03.
- 22 Dec 2026, owner: remove. 193 robot lines out (backup logs/xray_window_2026-12-22/play_record_before_removal.txt), his 6 lines of that morning kept; last.state files stay.
