# Tic Tac Toe Game

A modern, visually appealing Tic Tac Toe game built with Python and Tkinter.

## Features

- **Modern UI**: Clean dark-themed interface with smooth hover effects
- **Player Indicators**: Color-coded turns (Red for X, Blue for O)
- **Win Highlighting**: Winning cells are highlighted in green
- **Draw Detection**: Automatically detects when the game ends in a draw
- **New Game Button**: Easily restart the game at any time
- **Responsive Feedback**: Visual feedback on button hover

## Requirements

- Python 3.x
- Tkinter (included with Python standard library)

No additional packages required!

## How to Run

```bash
python tic_tac_toe.py
```

## How to Play

1. The game starts with Player X's turn
2. Click on any empty cell to place your mark
3. Players alternate turns between X and O
4. First player to get 3 marks in a row (horizontally, vertically, or diagonally) wins
5. Click "New Game" to restart

## Game Controls

| Action | Control |
|--------|---------|
| Make move | Click on empty cell |
| New game | Click "New Game" button |

## Win Conditions

A player wins by getting 3 of their marks in:
- Any row (horizontal)
- Any column (vertical)
- Either diagonal

## Code Structure

```
tic_tac_toe.py
├── Constants          # Colors and win patterns
├── TicTacToeGUI       # Main game class
│   ├── __init__       # Initialize game
│   ├── create_ui     # Build the interface
│   ├── make_move     # Handle player moves
│   ├── check_winner  # Check for winning condition
│   ├── highlight_win # Highlight winning cells
│   ├── is_draw       # Check for draw
│   ├── switch_player # Toggle players
│   └── reset_game    # Reset the board
└── Main              # Entry point
```

## Color Scheme

| Element | Color |
|---------|-------|
| Background | #1e272e (Dark) |
| Board | #485460 (Gray) |
| Buttons | #d2dae2 (Light Gray) |
| X Player | #ff4757 (Red) |
| O Player | #1e90ff (Blue) |
| Win Highlight | #2ed573 (Green) |

## License

MIT License

