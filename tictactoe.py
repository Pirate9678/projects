"""Two-player tic-tac-toe game played in the terminal.

Players take turns entering a row and column (0-2); X moves first.
The game ends when a player completes a row, column or diagonal,
or when the board fills up for a draw.
"""

def print_board(board):
    """Print the 3x3 board with rows separated by divider lines."""
    print("\n")
    for row in board:
        print(" | ".join(row))
        print("-" * 5)
    print("\n")

def check_winner(board, player):
    """Return True if `player` has a complete row, column or diagonal."""
    # Check rows
    for row in board:
        if all([cell == player for cell in row]):
            return True

    # Check columns
    for col in range(3):
        if all([board[row][col] == player for row in range(3)]):
            return True

    # Check diagonals
    if all([board[i][i] == player for i in range(3)]):
        return True
    if all([board[i][2 - i] == player for i in range(3)]):
        return True

    return False

def is_full(board):
    """Return True when every cell on the board is taken."""
    return all([cell != " " for row in board for cell in row])

def tic_tac_toe():
    """Run one two-player game until a win or a draw."""
    board = [[" " for _ in range(3)] for _ in range(3)]
    players = ["X", "O"]
    turn = 0

    print("🎮 Welcome to Tic Tac Toe!")
    print_board(board)

    while True:
        player = players[turn % 2]
        print(f"Player {player}'s turn")

        try:
            row = int(input("Enter row (0, 1, 2): "))
            col = int(input("Enter col (0, 1, 2): "))
        except ValueError:
            print("❌ Invalid input! Enter numbers 0, 1, or 2.")
            continue

        if 0 <= row < 3 and 0 <= col < 3 and board[row][col] == " ":
            board[row][col] = player
        else:
            print("❌ Invalid move! Try again.")
            continue

        print_board(board)

        if check_winner(board, player):
            print(f"🎉 Player {player} wins! 🎉")
            break

        if is_full(board):
            print("🤝 It's a draw!")
            break

        turn += 1

if __name__ == "__main__":
    tic_tac_toe()