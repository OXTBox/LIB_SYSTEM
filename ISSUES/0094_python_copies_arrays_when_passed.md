# 0094: Python copies a whole array every time it is handed to a function

**Status**: eased 23 Dec (xtalk_py own-apps-python), open for the rest

**What we saw** (23 Dec 2026, tg-09): BitEditor opened in 12.5 s in Python (0.34 s in OXT-Beyond). Three quarters of it was copying: its map is about 130
small arrays, handed over 16000 times. The xTalk engines copy only when one side changes something.

**Fix / workaround**: the copy itself is about four times faster now (xtalk/values.py copy_array): 4 to 5 s. The real cure is copy on change, a deep
change in the engine that touches every place an array is written; worth it only if a game or an app needs it.

**Log**
- 23 Dec 2026: opened (Opus).
