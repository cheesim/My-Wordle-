import random
import tkinter as tk
from words import WORD_LIST

BG_COLOR = "#121213"
EMPTY_TILE = "#1e1e1f"
GREEN = "#538d4e"
YELLOW = "#b59f3b"
GRAY = "#3a3a3c"

class WordleGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Wordle - Python Tkinter")
        self.root.geometry("420x560")
        self.root.configure(bg=BG_COLOR)
        self.root.resizable(False, False)

        self.secret_word = random.choice(WORD_LIST)
        self.current_row = 0
        self.current_guess = ""
        self.game_over = False
        self.wins = self.load_score()

        tk.Label(root, text="WORDLE", font=("Arial", 22, "bold"), bg=BG_COLOR, fg="white").pack(pady=10)
        self.lbl_score = tk.Label(root, text=f"Wins: {self.wins}", font=("Arial", 11), bg=BG_COLOR, fg="#aaaaaa")
        self.lbl_score.pack()

        grid_frame = tk.Frame(root, bg=BG_COLOR)
        grid_frame.pack(pady=15)

        self.tiles = []
        for r in range(6):
            row_tiles = []
            for c in range(5):
                tile = tk.Label(grid_frame, text="", width=4, height=2, font=("Arial", 18, "bold"),
                                bg=EMPTY_TILE, fg="white", relief="solid", bd=1)
                tile.grid(row=r, column=c, padx=4, pady=4)
                row_tiles.append(tile)
            self.tiles.append(row_tiles)

        self.lbl_status = tk.Label(root, text="Type a 5-letter word and press Enter", font=("Arial", 11), bg=BG_COLOR, fg="#ffcc00")
        self.lbl_status.pack(pady=5)

        btn_restart = tk.Button(root, text="New Game", font=("Arial", 11, "bold"),
                                bg=GREEN, fg="white", width=12, command=self.reset_game)
        btn_restart.pack(pady=10)

        self.root.bind("<Key>", self.handle_keypress)

    def load_score(self):
        try:
            f = open("score.txt", "r")
            score = int(f.read().strip())
            f.close()
            return score
        except:
            return 0

    def save_score(self):
        f = open("score.txt", "w")
        f.write(str(self.wins))
        f.close()

    def handle_keypress(self, event):
        if self.game_over:
            return

        key = event.keysym.upper()

        if key == "BACKSPACE":
            self.current_guess = self.current_guess[:-1]
            self.update_row()
        elif key == "RETURN":
            self.check_word()
        elif len(key) == 1 and key.isalpha() and len(self.current_guess) < 5:
            self.current_guess += key
            self.update_row()

    def update_row(self):
        for c in range(5):
            if c < len(self.current_guess):
                self.tiles[self.current_row][c].config(text=self.current_guess[c])
            else:
                self.tiles[self.current_row][c].config(text="")

    def check_word(self):
        if len(self.current_guess) < 5:
            self.lbl_status.config(text="Not enough letters!")
            return

        if self.current_guess not in WORD_LIST:
            self.lbl_status.config(text="Not in word list!")
            return

        self.lbl_status.config(text="")
        result_colors = [GRAY] * 5
        remaining_letters = list(self.secret_word)

        for i in range(5):
            if self.current_guess[i] == remaining_letters[i]:
                result_colors[i] = GREEN
                remaining_letters[i] = None

        for i in range(5):
            if result_colors[i] == GRAY and self.current_guess[i] in remaining_letters:
                result_colors[i] = YELLOW
                idx = remaining_letters.index(self.current_guess[i])
                remaining_letters[idx] = None

        for i in range(5):
            self.tiles[self.current_row][i].config(bg=result_colors[i])

        if self.current_guess == self.secret_word:
            self.game_over = True
            self.wins += 1
            self.save_score()
            self.lbl_score.config(text=f"Wins: {self.wins}")
            self.lbl_status.config(text=f"You won in {self.current_row + 1}/6 tries!")
        elif self.current_row == 5:
            self.game_over = True
            self.lbl_status.config(text=f"Game over! The word was: {self.secret_word}")
        else:
            self.current_row += 1
            self.current_guess = ""

    def reset_game(self):
        self.secret_word = random.choice(WORD_LIST)
        self.current_row = 0
        self.current_guess = ""
        self.game_over = False
        self.lbl_status.config(text="Type a 5-letter word and press Enter")

        for r in range(6):
            for c in range(5):
                self.tiles[r][c].config(text="", bg=EMPTY_TILE)

if __name__ == "__main__":
    root = tk.Tk()
    app = WordleGame(root)
    root.mainloop()
