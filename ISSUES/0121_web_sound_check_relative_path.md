# 0121: LIB_WEB's sound check says 0 games have sound when the projects folder is given as `..`

**Status**: open (the check only; the games have their sound)

**What we saw** (29 Dec 2026): a report that 0 of 66 LIB_WEB games have all their sounds. The owner hears the sounds in the online arcade.
- `node test/sounds.mjs ~/projects`: 66 of 66 games, music and all 473 sounds.
- `node test/sounds.mjs ..` (tried with Bat Duel): no music, every sound silent.

**Cause**: `cleanPath` in src/disk.ts drops a leading `..`, so files are looked for in the wrong folder. The first report's command was not found again: that it used a relative path is likely, not proven.

**Workaround**: give the full path.
**Fix, not made** (the branch web-referee was under test): in test/sounds.mjs, `path.resolve` the projects folder. Look at the other checks in test/ for the same.

**Log**
- 29 Dec 2026: opened (Opus).
