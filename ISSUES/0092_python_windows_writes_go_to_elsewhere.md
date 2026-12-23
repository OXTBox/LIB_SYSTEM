# 0092 Python on Windows: a file saved inside the play folder went to a folder deeper down

Status: fixed 22 Dec 2026 (xtalk_py, branch examples-review)

**Seen:** session 2, core_screen_recording: the owner could not tell where screenrecording.gif went. The recording itself was good
(800 x 450, 23 frames, 1.84 s), but it was not at the path the example shows.

**Cause:** `StackHost.sandboxed()` took every path with a drive letter for a foreign one, which is right under Linux only. By Windows' own
Python the play folder itself is `V:/...`, so its own files went to `files/elsewhere/V_/APPS/...`.

**Fix:** under Windows a drive path is compared with the play folder like any other (small and capital letters alike). Paths outside it still
go to `elsewhere`.

**Checked:** by Windows' Python, hidden: a GIF recorded and found where it was asked for; a path on C:, one beside the folder and one with `..`
still kept in. Linux: test_mouse, test_xt3d 383/383, the two examples that write files.

**Good to know:** in the play sessions "Documents" is the example's own test folder, not the real Documents:
`run_files/examples_xt/<name>_play/files/Documents`.
