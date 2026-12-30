## 2026-12-28
- Cloned template repo, synced dependencies, played test rounds.

- Spotted mixed layers in YatzyApp (scoring, dice, state, Textual UI) and unused old_bonus.

- Noted bugs to pin down later: bonus uses > 63 instead of >= 63, One pair picks first not highest, Two pairs duplicates 4-of-a-kind, Full house accepts 5-of-a-kind.

## 2026-12-30
- Added 8 UI characterisation tests in `tests/test_characterisation.py` covering Chance scoring, blocking holds/scores before roll 1, keeping held dice across a reroll, duplicate categories, `Sum` refusals, running out of rolls, and the current `> 63` bonus bug.

- Ran `test_characterisation` pytest and all 8 tests passed.

- Adjusted two test assertions during setup because scoring resets the dice and `choose()` does not jump to a specific upper row the way I first assumed.

- Stuff that is left to do: a full run through `EndScreen` and some branches in `src/yatzy/app.py` (skipped in Phase 2 to keep UI tests fast, and we planned them as unit tests after extracting `scoring` and `game`).