import tkinter as tk
from tkinter import messagebox, font

# -------------------- CONSTANTS --------------------
BG_COLOR = "#1e272e"
BOARD_BG = "#485460"
BTN_BG = "#d2dae2"
BTN_HOVER = "#a4b0be"
X_COLOR = "#ff4757"
O_COLOR = "#1e90ff"
WIN_COLOR = "#2ed573"
TEXT_COLOR = "#f1f2f6"

WIN_PATTERNS = [
    [(0, 0), (0, 1), (0, 2)],
    [(1, 0), (1, 1), (1, 2)],
    [(2, 0), (2, 1), (2, 2)],
    [(0, 0), (1, 0), (2, 0)],
    [(0, 1), (1, 1), (2, 1)],
    [(0, 2), (1, 2), (2, 2)],
    [(0, 0), (1, 1), (2, 2)],
    [(0, 2), (1, 1), (2, 0)]
]


class TicTacToeGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe")
        self.root.geometry("420x550")
        self.root.resizable(False, False)
        self.root.configure(bg=BG_COLOR)

        self.current_player = "X"
        self.game_over = False
        self.board = [["" for _ in range(3)] for _ in range(3)]

        self.create_ui()

    # -------------------- UI --------------------
    def create_ui(self):
        title = tk.Label(
            self.root,
            text="TIC TAC TOE",
            font=("Segoe UI", 26, "bold"),
            fg=TEXT_COLOR,
            bg=BG_COLOR
        )
        title.pack(pady=20)

        self.status = tk.Label(
            self.root,
            text="Player X's Turn",
            font=("Segoe UI", 14, "bold"),
            fg=X_COLOR,
            bg=BG_COLOR
        )
        self.status.pack(pady=10)

        board_frame = tk.Frame(self.root, bg=BOARD_BG)
        board_frame.pack(pady=20)

        self.buttons = []

        for i in range(3):
            row = []
            for j in range(3):
                btn = tk.Button(
                    board_frame,
                    text="",
                    font=("Segoe UI", 32, "bold"),
                    width=3,
                    height=1,
                    bg=BTN_BG,
                    relief="flat",
                    command=lambda r=i, c=j: self.make_move(r, c)
                )
                btn.grid(row=i, column=j, padx=8, pady=8)
                btn.bind("<Enter>", lambda e, b=btn: b.config(bg=BTN_HOVER))
                btn.bind("<Leave>", lambda e, b=btn: b.config(bg=BTN_BG))
                row.append(btn)
            self.buttons.append(row)

        reset_btn = tk.Button(
            self.root,
            text="New Game",
            font=("Segoe UI", 13, "bold"),
            bg="#ff6b81",
            fg="white",
            relief="flat",
            padx=20,
            pady=10,
            command=self.reset_game
        )
        reset_btn.pack(pady=25)

    # -------------------- GAME LOGIC --------------------
    def make_move(self, r, c):
        if self.game_over or self.board[r][c]:
            return

        self.board[r][c] = self.current_player
        color = X_COLOR if self.current_player == "X" else O_COLOR
        self.buttons[r][c].config(text=self.current_player, fg=color)

        winner, cells = self.check_winner()
        if winner:
            self.game_over = True
            self.highlight_win(cells)
            self.status.config(text=f"Player {winner} Wins!", fg=WIN_COLOR)
            messagebox.showinfo("Game Over", f"🎉 Player {winner} wins!")
            return

        if self.is_draw():
            self.game_over = True
            self.status.config(text="It's a Draw!", fg="#ffa502")
            messagebox.showinfo("Game Over", "🤝 It's a Draw!")
            return

        self.switch_player()

    def check_winner(self):
        for pattern in WIN_PATTERNS:
            values = [self.board[r][c] for r, c in pattern]
            if values[0] and values.count(values[0]) == 3:
                return values[0], pattern
        return None, None

    def highlight_win(self, cells):
        for r, c in cells:
            self.buttons[r][c].config(bg=WIN_COLOR, fg="white")

    def is_draw(self):
        return all(self.board[i][j] for i in range(3) for j in range(3))

    def switch_player(self):
        self.current_player = "O" if self.current_player == "X" else "X"
        color = X_COLOR if self.current_player == "X" else O_COLOR
        self.status.config(text=f"Player {self.current_player}'s Turn", fg=color)

    def reset_game(self):
        self.current_player = "X"
        self.game_over = False
        self.board = [["" for _ in range(3)] for _ in range(3)]

        for row in self.buttons:
            for btn in row:
                btn.config(text="", bg=BTN_BG, fg="black")

        self.status.config(text="Player X's Turn", fg=X_COLOR)


# -------------------- MAIN --------------------
if __name__ == "__main__":
    root = tk.Tk()
    TicTacToeGUI(root)
    root.mainloop()
