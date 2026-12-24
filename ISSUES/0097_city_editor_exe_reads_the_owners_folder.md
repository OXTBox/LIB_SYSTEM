# 0097: the published CityEditor.exe only works on the owner's PC

**Status**: set aside 23 Dec

**What happens**: LIB_CITY/CityEditor.exe was built 29 Nov 2026, a day before the launcher lost its written-in WSL address (LIB_DEV 76d9dec). Started from
`C:\tg10_fresh\city3`, it ran the scripts of `~/projects` instead of those beside it (seen in the launcher log). A stranger has no such folder.

**Cure**: put a copy of LIB_SCREENS/games/GameList.exe in its place, named CityEditor.exe. Tried in the test copy 23 Dec: it opens with the three folders of the page.

**Log**
- 23 Dec 2026: opened (Opus), found by tg-10.
- 23 Dec 2026: the owner: the City Editor does not ship and gets a ground up rework (tube ce-01). Not fixed.
