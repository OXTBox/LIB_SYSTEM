# 0112: taking a stack apart lost the names inside nested arrays

**Status**: fixed (branch xtjson-window, LIB_XTJSON; not merged)

**What we saw** (27 Dec 2026): a custom property holding an array in an array came out with an empty name: `{"": {"deep": "x"}}` where it should say `{"one": {"deep": "x"}}`.

**Cause**: `jPair(tKey, jAny(pArr[tKey]))` in the harvester: jAny comes back to the same handler for the inner array, and the name standing in the outer call is lost.
The same engine trap was already noted twice in that script (error 242, nested groups).

**Fix**: the inner value is made first, in a line of its own; then the pair. Also in the sampling of big stacks.

**Discoveries**: comparing a harvest with the harvest of its rebuild could not show it: both lost the name. Only reading the property itself did.
**Harvests made before 27 Dec 2026 may have empty names in nested arrays** (XTJSON folder, xtalk_py's test stacks). Take a stack apart again when its array properties matter. Not checked: which ones.

**Log**
- 27 Dec 2026: found by the new round trip test, fixed (Opus).
