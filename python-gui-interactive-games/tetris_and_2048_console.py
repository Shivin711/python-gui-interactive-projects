import tkinter as tk
import random

class Game2048:
    COLORS = {0: 'azure4', 2: '#eee4da', 4: '#ede0c8', 8: '#f2b179', 16: '#f59563', 32: '#f67c5f', 64: '#f65e3b', 128: '#edcf72', 256: '#edcc61', 512: '#edc850', 1024: '#edc53f', 2048: '#edc22e'}

    def __init__(self, master, main_game):
        self.master = master
        self.main_game = main_game
        self.master.title("2048")
        self.grid = [[0] * 4 for _ in range(4)]
        self.create_widgets()
        self.reset_game()
        self.update_grid()
        self.master.bind("<Key>", self.handle_keypress)

    def create_widgets(self):
        self.frame = tk.Frame(self.master, bg='azure3')
        self.frame.grid(sticky=tk.N + tk.S + tk.E + tk.W)

        self.cells = []
        for row in range(4):
            row_cells = []
            for col in range(4):
                cell = tk.Frame(self.frame, bg='azure4', width=100, height=100)
                cell.grid(row=row, column=col, padx=5, pady=5)
                t = tk.Label(self.frame, text="", bg='azure4', font=("Helvetica", 32, "bold"))
                t.grid(row=row, column=col)
                row_cells.append(t)
            self.cells.append(row_cells)

    def reset_game(self):
        self.grid = [[0] * 4 for _ in range(4)]
        self.add_random_tile()
        self.add_random_tile()

    def add_random_tile(self):
        empty_cells = [(r, c) for r in range(4) for c in range(4) if self.grid[r][c] == 0]
        if empty_cells:
            r, c = random.choice(empty_cells)
            self.grid[r][c] = 2 if random.random() < 0.9 else 4

    def handle_keypress(self, event):
        if event.keysym in ['Up', 'Down', 'Left', 'Right']:
            if self.move(event.keysym):
                self.add_random_tile()
                self.update_grid()
                if not self.can_move():
                    self.game_over()
                    self.game_over()

    def move(self, direction):
        def slide(row):
            new_row = [i for i in row if i != 0]
            for i in range(len(new_row) - 1):
                if new_row[i] == new_row[i + 1]:
                    new_row[i] *= 2
                    new_row[i + 1] = 0
            new_row = [i for i in new_row if i != 0]
            return new_row + [0] * (4 - len(new_row))

        if direction == 'Left':
            new_grid = [slide(row) for row in self.grid]
        elif direction == 'Right':
            new_grid = [slide(row[::-1])[::-1] for row in self.grid]
        elif direction == 'Up':
            new_grid = list(map(list, zip(*[slide(row) for row in zip(*self.grid)])))
        elif direction == 'Down':
            new_grid = list(map(list, zip(*[slide(row[::-1])[::-1] for row in zip(*self.grid)])))

        if new_grid != self.grid:
            self.grid = new_grid
            return True
        return False

    def update_grid(self):
        for r in range(4):
            for c in range(4):
                value = self.grid[r][c]
                if value == 0:
                    self.cells[r][c].configure(text="", bg=self.COLORS[0])
                else:
                    self.cells[r][c].configure(text=str(value), bg=self.COLORS[value])

    def can_move(self):
        for row in self.grid:
            for c in range(3):
                if row[c] == row[c + 1] or row[c] == 0 or row[c + 1] == 0:
                    return True
        for col in zip(*self.grid):
            for r in range(3):
                if col[r] == col[r + 1] or col[r] == 0 or col[r + 1] == 0:
                    return True
        return False

    def game_over(self):
        self.master.unbind("<Key>")
        game_over_frame = tk.Frame(self.master, bg='red', bd=3)
        game_over_frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        tk.Label(game_over_frame, text="GAME OVER", bg='red', fg='white', font=("Helvetica", 48, "bold")).pack()
        self.master.after(1000, self.main_game.show_menu)

class Tetris:
    def __init__(self, master, main_game):
        self.master = master
        self.main_game = main_game
        self.master.title("Tetris")
        self.canvas = tk.Canvas(master, width=300, height=600, bg="black")
        self.canvas.pack()
        self.board = [[0] * 10 for _ in range(20)]
        self.tetrominoes = [ [(0, 1), (1, 1), (2, 1), (3, 1)]  ,  [(0, 1), (1, 1), (2, 1), (2, 0)]  ,  [(0, 0), (0, 1), (1, 1), (2, 1)]  ,  [(0, 1), (1, 1), (1, 0), (2, 0)]  ,  [(0, 0), (1, 0), (1, 1), (2, 1)]  ,  [(1, 0), (1, 1), (0, 1), (1, 2)]  ,  [(0, 0), (1, 0), (0, 1), (1, 1)] ]
        
        self.colors = ["cyan", "blue", "orange", "green", "red", "purple", "yellow"]
        self.current_tetromino = self.new_tetromino()
        self.score = 0
        self.running = True
        self.draw_board()
        self.master.bind("<KeyPress>", self.handle_keypress)
        self.update()

    def new_tetromino(self):
        shape = random.choice(self.tetrominoes)
        color = self.colors[self.tetrominoes.index(shape)]
        return [(x, y, color) for x, y in shape]

    def draw_board(self):
        self.canvas.delete("all")
        for y in range(20):
            for x in range(10):
                if self.board[y][x]:
                    self.canvas.create_rectangle(x * 30, y * 30, x * 30 + 30, y * 30 + 30, fill=self.board[y][x])
        for x, y, color in self.current_tetromino:
            self.canvas.create_rectangle(x * 30, y * 30, x * 30 + 30, y * 30 + 30, fill=color)
        self.canvas.create_text(150, 10, text=f"Score: {self.score}", fill="white", font=("Helvetica", 16))

    def handle_keypress(self, event):
        if event.keysym in ["Left", "Right", "Down"]:
            self.move_tetromino(event.keysym)
        elif event.keysym == "Up":
            self.rotate_tetromino()

    def move_tetromino(self, direction):
        if not self.running: return
        dx, dy = {"Left": -1, "Right": 1, "Down": 0}.get(direction, 0), {"Down": 1}.get(direction, 0)
        new_tetromino = [(x + dx, y + dy, color) for x, y, color in self.current_tetromino]
        if self.valid_tetromino(new_tetromino):
            self.current_tetromino = new_tetromino
        elif direction == "Down":
            for x, y, color in self.current_tetromino:
                self.board[y][x] = color
            self.current_tetromino = self.new_tetromino()
            self.clear_lines()
            if not self.valid_tetromino(self.current_tetromino):
                self.running = False
                self.draw_game_over()
        self.draw_board()

    def rotate_tetromino(self):
        if not self.running: return
        cx, cy = self.current_tetromino[1][:2]
        new_tetromino = [(cx + cy - y, cy - cx + x, color) for x, y, color in self.current_tetromino]
        if self.valid_tetromino(new_tetromino):
            self.current_tetromino = new_tetromino
        self.draw_board()

    def valid_tetromino(self, tetromino):
        return all(0 <= x < 10 and 0 <= y < 20 and not self.board[y][x] for x, y, color in tetromino)

    def clear_lines(self):
        new_board = [row for row in self.board if not all(row)]
        lines_cleared = 20 - len(new_board)
        self.score += 100 * lines_cleared
        new_board = [[0] * 10 for _ in range(lines_cleared)] + new_board
        self.board = new_board

    def draw_game_over(self):
        game_over_frame = tk.Frame(self.master, bg='red', bd=3)
        game_over_frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        tk.Label(game_over_frame, text="GAME OVER", bg='tomato', fg='white', font=("Helvetica", 35, "bold")).pack()
        self.master.after(1000, self.main_game.show_menu)

    def update(self):
        if self.running:
            self.move_tetromino("Down")
            self.master.after(500, self.update)

class MainGame:
    def __init__(self, master):
        self.master = master
        self.frame = tk.Frame(self.master, bg="tomato")
        self.frame.pack()

        self.label = tk.Label(self.frame, text="Select a game:", font=("Times New Roman", 20), bg="bisque", fg="burlywood4")
        self.label.pack(pady=20)

        self.btn_2048 = tk.Button(self.frame, text="2048", command=self.play_2048, width=20, height=2, bg="light sky blue")
        self.btn_2048.pack(pady=10)

        self.btn_tetris = tk.Button(self.frame, text="Tetris", command=self.play_tetris, width=20, height=2, bg="light sky blue")
        self.btn_tetris.pack(pady=10)

    def play_2048(self):
        self.frame.destroy()
        Game2048(self.master, self)

    def play_tetris(self):
        self.frame.destroy()
        Tetris(self.master, self)

    def show_menu(self):
        self.master.destroy()
        new_master = tk.Tk()
        MainGame(new_master)
        new_master.mainloop()

if __name__ == "__main__":
    window = tk.Tk()
    main_game = MainGame(window)
    window.mainloop()