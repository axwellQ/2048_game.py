import tkinter as tk
import random
import json
import os

class Game2048(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("2048")
        self.configure(bg="#faf8ef")
        self.resizable(False, False)

        self.score = 0
        self.record = self.load_record()

        # Заголовок
        tk.Label(self, text="2048", font=("Arial", 40, "bold"), bg="#faf8ef", fg="#776e65").grid(row=0, column=0, columnspan=2, pady=(10, 0))

        # Панель с очками
        self.score_label = tk.Label(self, text=f"Счёт: {self.score}", font=("Arial", 14), bg="#bbada0", fg="white", width=15, height=2)
        self.score_label.grid(row=1, column=0, padx=5, pady=10)

        self.record_label = tk.Label(self, text=f"Рекорд: {self.record}", font=("Arial", 14), bg="#bbada0", fg="white", width=15, height=2)
        self.record_label.grid(row=1, column=1, padx=5, pady=10)

        # Кнопка новой игры
        self.reset_button = tk.Button(self, text="Новая игра", font=("Arial", 12, "bold"), bg="#8f7a66", fg="white",
                                      command=self.new_game)
        self.reset_button.grid(row=2, column=0, columnspan=2, pady=(0, 10))

        # Игровое поле
        self.frame = tk.Frame(self, bg="#bbada0", bd=5)
        self.frame.grid(row=3, column=0, columnspan=2)

        self.cells = []
        for i in range(4):
            row = []
            for j in range(4):
                cell = tk.Label(self.frame, text="", width=4, height=2, font=("Arial", 24, "bold"),
                                bg="#cdc1b4", fg="#776e65", relief="ridge", borderwidth=2)
                cell.grid(row=i, column=j, padx=5, pady=5)
                row.append(cell)
            self.cells.append(row)

        self.colors = {
            0: ("#cdc1b4", "#776e65"),
            2: ("#eee4da", "#776e65"),
            4: ("#ede0c8", "#776e65"),
            8: ("#f2b179", "#f9f6f2"),
            16: ("#f59563", "#f9f6f2"),
            32: ("#f67c5f", "#f9f6f2"),
            64: ("#f65e3b", "#f9f6f2"),
            128: ("#edcf72", "#f9f6f2"),
            256: ("#edcc61", "#f9f6f2"),
            512: ("#edc850", "#f9f6f2"),
            1024: ("#edc53f", "#f9f6f2"),
            2048: ("#edc22e", "#f9f6f2"),
            4096: ("#3c3a32", "#f9f6f2"),
            8192: ("#3c3a32", "#f9f6f2"),
        }

        self.grid_data = [[0] * 4 for _ in range(4)]
        self.bind("<Key>", self.handle_key)

        self.new_game()

    def new_game(self):
        self.score = 0
        self.grid_data = [[0] * 4 for _ in range(4)]
        self.add_random_tile()
        self.add_random_tile()
        self.update_ui()

    def add_random_tile(self):
        empty = [(i, j) for i in range(4) for j in range(4) if self.grid_data[i][j] == 0]
        if empty:
            i, j = random.choice(empty)
            self.grid_data[i][j] = random.choice([2, 4])

    def compress(self, row):
        new_row = [i for i in row if i != 0]
        new_row += [0] * (4 - len(new_row))
        return new_row

    def merge(self, row):
        for i in range(3):
            if row[i] != 0 and row[i] == row[i + 1]:
                row[i] *= 2
                self.score += row[i]
                row[i + 1] = 0
        return row

    def move_left(self):
        new_grid = []
        for row in self.grid_data:
            compressed = self.compress(row)
            merged = self.merge(compressed)
            new_row = self.compress(merged)
            new_grid.append(new_row)
        self.grid_data = new_grid

    def reverse(self, row):
        return row[::-1]

    def transpose(self, grid):
        return [list(row) for row in zip(*grid)]

    def move_right(self):
        self.grid_data = [self.reverse(row) for row in self.grid_data]
        self.move_left()
        self.grid_data = [self.reverse(row) for row in self.grid_data]

    def move_up(self):
        self.grid_data = self.transpose(self.grid_data)
        self.move_left()
        self.grid_data = self.transpose(self.grid_data)

    def move_down(self):
        self.grid_data = self.transpose(self.grid_data)
        self.move_right()
        self.grid_data = self.transpose(self.grid_data)

    def handle_key(self, event):
        key = event.keysym
        prev = [row[:] for row in self.grid_data]

        if key == "Left":
            self.move_left()
        elif key == "Right":
            self.move_right()
        elif key == "Up":
            self.move_up()
        elif key == "Down":
            self.move_down()
        else:
            return

        if self.grid_data != prev:
            self.add_random_tile()
            self.update_ui()

    def update_ui(self):
        for i in range(4):
            for j in range(4):
                val = self.grid_data[i][j]
                bg, fg = self.colors.get(val, ("#3c3a32", "white"))
                self.cells[i][j].config(
                    text=str(val) if val else "",
                    bg=bg,
                    fg=fg
                )
        self.score_label.config(text=f"Счёт: {self.score}")
        if self.score > self.record:
            self.record = self.score
            self.save_record()
        self.record_label.config(text=f"Рекорд: {self.record}")

    def save_record(self):
        with open("record.json", "w") as f:
            json.dump({"record": self.record}, f)

    def load_record(self):
        if os.path.exists("record.json"):
            with open("record.json", "r") as f:
                return json.load(f).get("record", 0)
        return 0


if __name__ == "__main__":
    app = Game2048()
    app.mainloop()
