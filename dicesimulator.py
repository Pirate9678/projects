"""A simple command-line dice simulator.

Press Enter to roll a six-sided die, or type 'q' to quit.
"""

import random

def roll_dice():
    """Return a random dice value between 1 and 6 (inclusive)."""
    return random.randint(1, 6)

def dice_simulator():
    """Run the interactive roll-until-quit loop."""
    print("🎲 Welcome to the Dice Simulator 🎲")
    while True:
        user_input = input("Press Enter to roll the dice or type 'q' to quit: ").lower()
        if user_input == 'q':
            print("Thanks for playing! Goodbye 👋")
            break
        else:
            print(f"You rolled: {roll_dice()}")

if __name__ == "__main__":
    dice_simulator()