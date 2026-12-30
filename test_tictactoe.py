"""Tests for tic-tac-toe win and draw detection."""

from tictactoe import check_winner, is_full


def test_row_win():
    """Three in a row wins for that player only."""
    board = [["X", "X", "X"], ["O", "O", " "], [" ", " ", " "]]
    assert check_winner(board, "X")
    assert not check_winner(board, "O")


def test_full_board_without_winner_is_draw():
    """A filled board with no line is full and has no winner."""
    board = [["X", "O", "X"], ["X", "O", "O"], ["O", "X", "X"]]
    assert is_full(board)
    assert not check_winner(board, "X")
    assert not check_winner(board, "O")
