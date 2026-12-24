# 0094: Python copies a whole array every time it is handed to a function

**Status**: mostly fixed 24 Dec (xtalk_py face-studio-python); open for handlers that also write or call out

**What we saw** (23 Dec 2026, tg-09): BitEditor opened in 12.5 s in Python (0.34 s in OXT-Beyond). Three quarters of it was copying: its map is about 130
small arrays, handed over 16000 times. The xTalk engines copy only when one side changes something.

**Fix / workaround**: the copy itself is about four times faster now (xtalk/values.py copy_array): 4 to 5 s. The real cure is copy on change, a deep
change in the engine that touches every place an array is written; worth it only if a game or an app needs it.

**Log**
- 23 Dec 2026: opened (Opus).
- 23 Dec 2026, the owner: BitEditor "totally unusable, several second lag between mousedown and action". Measured alone: a click on the map takes 3.1 s of
  script, on a quiet PC. Ed.StrokeEnd > Ed.Build3D > CellMap.LevelSegments; 14490 copies of the map (2.2 million arrays) a click, 5.3 of 9.3 s under
  the profiler. Tube x1-22, at the bottom by his word: copy on change.
- 24 Dec 2026 (fa-01, Opus): the Face Studio's looks took 0.1 to 1 second for the same reason. New xtalk/borrow.py: a parameter a handler only
  reads is not copied, when nothing that runs meanwhile can change the caller's array (worked out from the script; anything unknown: a copy, as
  before). BitEditor opens in 1.6 s (3.9), a click on its map takes 0.6 s (2.8), both measured with XTALK_BORROW=0 against 1 on the same minute.
  Real copy on change (tube x1-22) is still not made: a handler that sets a property, reads a field or writes an array of the script still copies.
