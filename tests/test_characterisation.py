"""Characterisation tests: what the game does today, bugs and all, through its user interface."""

from helper import choose, hold, roll


def test_a_roll_scored_as_chance(play):
    screen = play([1, 2, 3, 4, 5], roll() + choose("Chance"))

    assert screen.scores["Chance"] == "15"
    assert screen.scores["Total"] == "15"
    assert screen.status == "Chance: 15 points."
    assert "Round 2 of 15" in screen.info


def test_cannot_score_before_rolling(play):
    screen = play([], choose("Chance"))

    assert screen.status == "Roll the dice first."
    assert screen.scores["Chance"] == ""


def test_cannot_hold_before_first_roll(play):
    screen = play([], hold(1))

    assert screen.status == "Roll the dice first."
    assert screen.held == [False, False, False, False, False]


def test_held_dice_stay_on_reroll(play):
    screen = play(
        [1, 2, 3, 4, 5, 6, 6, 6],
        roll() + hold(1, 2) + roll(),
    )

    assert screen.dice == [1, 2, 6, 6, 6]
    assert screen.held == [True, True, False, False, False]


def test_duplicate_category_is_refused(play):
    screen = play(
        [1, 2, 3, 4, 5, 2, 2, 2, 2, 2],
        roll() + choose("Chance") + roll() + choose("Chance"),
    )

    assert screen.status == "Chance is already used. Choose another category."


def test_sum_row_is_refused(play):
    screen = play([1, 2, 3, 4, 5], roll() + choose("Sum"))

    assert screen.status == "Choose a category, not a sum."


def test_no_rolls_left_message_and_hold_refusal(play):
    screen = play(
        [1, 2, 3, 4, 5, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3],
        roll() + roll() + roll() + hold(1) + roll(),
    )

    assert screen.status == "No rolls left: choose a category and press enter."


def test_upper_bonus_requires_64_today(play):
    # Bug pinned down: current code checks u > 63 instead of u >= 63.
    dice = [5] * 75
    keys = []
    for cat in ["Ones", "Twos", "Threes", "Fours", "Fives", "Sixes"]:
        keys += roll() + choose(cat)
    screen = play(dice, keys)

    assert screen.scores["Bonus"] == ""
