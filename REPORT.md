# Assignment 2: *the name of your group*

<!--
The group's report: 1–2 pages, in your own words. Keep the headings, and replace each comment with your text.
Write as you go: notes from each phase are much easier to turn into a report than memory. PLAYBOOK.md says what
each phase asks you to note down.
-->

| Member | Part |
|---|---|
| Layth Al Mardini | scoring, plus hint binding and UI wiring in app |
| Rabie | game, plus layout/bindings support in app |

## What we found

- Layers: scoring, dice, state, and Textual UI are all inside YatzyApp in src/yatzy/app.py; action_score and show mix state changes with rendering.
- Smells: God/mixed-layer class (YatzyApp), long methods with # noqa: C901 (calc, action_score, show), magic numbers (63, 50, 3, 15), dead code (old_bonus).
- Testability barriers: direct random.randint calls, no standalone Game class, no constructor seam for starting from a partial scorecard.
- Bugs: upper bonus checks > 63 instead of >= 63; One pair returns first pair instead of highest; Two pairs double-counts four of a kind; Full house accepts five of a kind; end-game upper sum indexes self.sc[x] directly.

## How we worked

<!--
Phases 2–4, in short: the characterisation tests, how you split the code into three parts and what the boundaries
between them are (the names of the functions and the data they pass), and what each of you did with your part.
Refer to commits where it helps. Say which bugs you fixed, and how the test came first.
-->

## The numbers before and after

<!--
Phase 6. The measurements at the tags before and after (and extra, if you did phase 7), in a table: cyclomatic and
cognitive complexity (the average, and the worst function), maintainability index, lines of code, number of
functions, number of tests and coverage. Say how to repeat them: the tags and the command. Then say what the numbers
show, and what they do not.
-->

| Measure | `before` | `after` |
|---|---|---|
| | | |

## The new feature

<!-- Phase 5. What it does, why you chose it, and how TDD went: the first test, and what the tests drove. -->

## Extra improvement (optional)

<!--
Phase 7, if you did it. What you changed to improve the metrics further, the numbers at the tag extra, and whether
the code got better or only the numbers did. Delete this section if you did not do phase 7.
-->

## What we take with us

<!-- What you learned as a group: what worked, what you would do differently, and what surprised you. -->
