import tkinter as tk
from tkinter import messagebox
import random

class SudokuGame:
    def __init__(self, master):
        self.master = master
        self.master.title("Sudoku")
        self.board = self.generate_sudoku()
        self.solution = [row[:] for row in self.board]
        self.solve_sudoku(self.solution)
        self.create_widgets()

    def create_widgets(self):
        self.frames = [[None]*9 for _ in range(9)]
        self.cells = [[None]*9 for _ in range(9)]
        for r in range(9):
            for c in range(9):
                # Create frames for thicker 3x3 grid borders
                frame = tk.Frame(self.master, width=60, height=60, bg="black")
                frame.grid_propagate(False)
                padx = 3 if c % 3 == 0 else 1
                pady = 3 if r % 3 == 0 else 1
                frame.grid(row=r, column=c, padx=(padx, 1), pady=(pady, 1))

                cell = tk.Entry(frame, width=2, font=("Helvetica", 18), justify='center', fg="white", bg="royal blue", relief="flat")
                if self.board[r][c] != 0:
                    cell.insert(0, str(self.board[r][c]))
                    cell.config(state='readonly', readonlybackground='blue')
                cell.pack(expand=True, fill='both')
                self.cells[r][c] = cell

        self.solve_button = tk.Button(self.master, text="Solve", command=self.solve_button_clicked)
        self.solve_button.grid(row=9, column=0, columnspan=3, pady=10, sticky='nsew')


        self.reset_button = tk.Button(self.master, text="Reset", command=self.reset_button_clicked)
        self.reset_button.grid(row=9, column=3, columnspan=3, pady=10, sticky='nsew')

        self.check_button = tk.Button(self.master, text="Check", command=self.check_button_clicked)
        self.check_button.grid(row=9, column=6, columnspan=3, pady=10, sticky='nsew')

    def generate_sudoku(self):
        base = 3
        side = base * base
        nums = random.sample(range(1, side + 1), side)
        board = [[nums[(base * (r % base) + r // base + c) % side] for c in range(side)] for r in range(side)]

        for r in range(side):
            rows = base * (r // base)
            board[r] = board[r][rows:] + board[r][:rows]

        squares = side * side
        empties = squares * 3 // 4
        for p in random.sample(range(squares), empties):
            board[p // side][p % side] = 0

        return board

    def solve_button_clicked(self):
        self.solve_sudoku(self.board)
        self.update_cells()

    def reset_button_clicked(self):
        self.board = self.generate_sudoku()
        self.update_cells()

    def check_button_clicked(self):
        for r in range(9):
            for c in range(9):
                if self.cells[r][c].get() != str(self.solution[r][c]):
                    messagebox.showerror("Error", "Incorrect solution!")
                    return
        messagebox.showinfo("Success", "Correct solution!")

    def solve_sudoku(self, board):
        empty = self.find_empty(board)
        if not empty:
            return True
        row, col = empty

        for num in range(1, 10):
            if self.valid(board, num, row, col): 
                board[row][col] = num
                if self.solve_sudoku(board):
                    return True
                board[row][col] = 0
        return False

    def find_empty(self, board):
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == 0:
                    return (i, j)
        return None

    def valid(self, board, num, row, col):
        for i in range(len(board[0])):
            if board[row][i] == num:
                return False
        for i in range(len(board)):
            if board[i][col] == num:
                return False
        box_x = col // 3
        box_y = row // 3
        for i in range(box_y * 3, box_y * 3 + 3):
            for j in range(box_x * 3, box_x * 3 + 3):
                if board[i][j] == num:
                    return False
        return True

    def update_cells(self):
        for r in range(9):
            for c in range(9):
                self.cells[r][c].config(state='normal', readonlybackground='blue')
                if self.board[r][c] != 0:
                    self.cells[r][c].delete(0, 'end')
                    self.cells[r][c].insert(0, str(self.board[r][c]))
                    self.cells[r][c].config(state='readonly', readonlybackground='royal blue')
                else:
                    self.cells[r][c].delete(0, 'end')

if __name__ == "__main__":
    root = tk.Tk()
    game = SudokuGame(root)
    root.mainloop()