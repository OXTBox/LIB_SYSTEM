# 0099: "ask" shows no box in Script_Launcher.exe and answers with its own request

**Status:** fixed in the downloads' launchers (LIB_PUBLIC branch energy-editor-download); open in LIB_DEV's own Script_Launcher.exe
**Opened:** 23 Dec 2026 · **Area:** Script_Launcher.exe, the itch.io downloads

## What we saw
The owner's Rename in the Energy Editor called the power "ask plain...New name for...". `it` held the dialogData: "ask plain", title, question, start text, a flag, with nulls between.

## Cause
The .exe was saved as a standalone without the Ask Dialog (Answer Dialog is in it). No error comes: check `there is a stack "Ask Dialog"`.

## Fix
LIB_PUBLIC/itch/ask_dialog.livecodescript, loaded by the launcher scripts when there is no Ask Dialog.
For good: tick Ask Dialog when Script_Launcher is saved as a standalone.

## Discoveries
- A script loaded by this .exe starts hidden; `ask` does not wait for a hidden dialog, and the .exe ends when it sees no window. `show` / `set the visible ... to true` first.
- In a popup menu's line, "/" starts a shortcut key: "Grid on/off" arrives in menuPick as "Grid on".
