"""Tests for the dice simulator's roll range."""

from dicesimulator import roll_dice


def test_roll_dice_stays_within_one_to_six():
    """Every roll is a valid face of a six-sided die."""
    for _ in range(100):
        assert 1 <= roll_dice() <= 6
