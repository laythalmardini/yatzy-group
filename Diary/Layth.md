## 2026-12-28
- Cloned template repo, synced dependencies, played test rounds.
- Spotted mixed layers in YatzyApp (scoring, dice, state, Textual UI) and unused old_bonus.
- Noted bugs to pin down later: bonus uses > 63 instead of >= 63, One pair picks first not highest, Two pairs duplicates 4-of-a-kind, Full house accepts 5-of-a-kind.
