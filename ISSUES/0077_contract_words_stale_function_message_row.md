# 0077: contract words are stale; make_names.py reads `function Game.OnSetting` as a word called "function"

**Status**: open (22 Dec 2026)

**What happens**: `python3 -I LIB_ig3d/tools/make_names.py --check` says `STALE Data/contract_words.txt`.
The contract got a new message row on 21 Dec (DeepDive pause screen, 7eb6c48):
`` `function Game.OnSetting pName, pStep` ``. Made again, the words file would get this row:
`message <empty group> function  function pStep ...` - make_names.py's shape() takes the first word,
`function`, as the name, so the group is empty and Game.OnSetting is lost.

Found while making t46 (the suggestion list) green: t46 reads the words file as it is on disk today
(99 words) and was updated to that. Once this is mended and the words made anew, t46 will count
100 (11 messages) and its first count needs one more.

**Fix**: none yet. Either make_names.py skips a leading `function` word in a form, or the contract row
says it another way (e.g. `Game.OnSetting(pName, pStep)` with "a function" in the meaning). Which
spelling the contract uses is the owner's call; then run make_names.py and update t46's 99.

**Log**
- 22 Dec 2026: found for tg-02 (every test set green).
