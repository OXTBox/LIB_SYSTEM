# 0120: the full test run stops at its start when LIB_MCP's standalone is slow to answer

**Status**: open, workaround `--no-mcp`

**What we saw** (29 Dec 2026, evening): `run_all_tests.sh` ended at once with a Python error (TimeoutExpired) and ran no test.

**Cause**: run_all_tests.py asks the standalone `ping` with timeout=20 and does not catch the timeout. "No answer in 20 seconds" should count as "does not answer": skip the mcp parts and say so. Why the ping took so long is not known; about 15 minutes later it answered in 0.2 seconds.

**Workaround**: run with `--no-mcp`; when the ping answers, run the mcp parts one by one with `--only`.

**Log**
- 29 Dec 2026: opened (Opus). Not mended.
