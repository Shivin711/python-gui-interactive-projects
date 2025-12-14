import tkinter as tk
import random

class SnakeGame:
    def __init__(self, master):
        self.master = master
        self.master.title("Snake Game")
        self.width = 600
        self.height = 400
        self.cell_size = 20
        self.direction = "Right"
        self.running = True
        self.food_count = 10
        self.bad_food_count = 5
        self.score = 0

        self.canvas = tk.Canvas(master, width=self.width, height=self.height, bg="black")
        self.canvas.pack()

        self.snake = self.create_initial_snake()
        self.foods = []
        self.bad_foods = []
        self.create_food()

        self.draw_elements()
        self.update_score()
        self.master.bind("<KeyPress>", self.change_direction)
        self.update()

    def create_initial_snake(self):
        mid_x = (self.width // self.cell_size) // 2
        mid_y = (self.height // self.cell_size) // 2
        return [(mid_x - 2, mid_y), (mid_x - 1, mid_y), (mid_x, mid_y)]

    def create_food(self):
        while len(self.foods) < self.food_count:
            x = random.randint(1, (self.width // self.cell_size) - 3)
            y = random.randint(1, (self.height // self.cell_size) - 3)
            food = (x, y)
            if food not in self.snake and food not in self.foods and food not in self.bad_foods:
                self.foods.append(food)

        while len(self.bad_foods) < self.bad_food_count:
            x = random.randint(1, (self.width // self.cell_size) - 3)
            y = random.randint(1, (self.height // self.cell_size) - 3)
            bad_food = (x, y)
            if bad_food not in self.snake and bad_food not in self.foods and bad_food not in self.bad_foods:
                self.bad_foods.append(bad_food)

    def draw_elements(self):
        self.canvas.delete("all")
        for i, (x, y) in enumerate(self.snake):
            color = "white" if i == len(self.snake) - 1 else "blue"
            self.canvas.create_rectangle(x * self.cell_size, y * self.cell_size,
                                         (x + 1) * self.cell_size, (y + 1) * self.cell_size, fill=color)
        for fx, fy in self.foods:
            self.canvas.create_oval(fx * self.cell_size, fy * self.cell_size,
                                         (fx + 1) * self.cell_size, (fy + 1) * self.cell_size, fill="green")
        for bx, by in self.bad_foods:
            self.canvas.create_oval(bx * self.cell_size, by * self.cell_size,
                                         (bx + 1) * self.cell_size, (by + 1) * self.cell_size, fill="red")

        self.update_score()

    def change_direction(self, event):
        if self.running and event.keysym in ["Up", "Down", "Left", "Right"]:
            if (event.keysym == "Up" and self.direction != "Down") or \
               (event.keysym == "Down" and self.direction != "Up") or \
               (event.keysym == "Left" and self.direction != "Right") or \
               (event.keysym == "Right" and self.direction != "Left"):
                self.direction = event.keysym

    def update(self):
        if not self.running:
            return

        head_x, head_y = self.snake[-1]
        if self.direction == "Right":
            new_head = (head_x + 1, head_y)
        elif self.direction == "Left":
            new_head = (head_x - 1, head_y)
        elif self.direction == "Up":
            new_head = (head_x, head_y - 1)
        elif self.direction == "Down":
            new_head = (head_x, head_y + 1)

        if (new_head[0] < 1 or new_head[0] >= (self.width // self.cell_size) - 1 or
            new_head[1] < 1 or new_head[1] >= (self.height // self.cell_size) - 1 or
            new_head in self.snake or
            new_head in self.bad_foods):
            self.running = False
            game_over_frame = tk.Frame(self.master, bg='red', bd=3)
            game_over_frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
            tk.Label(game_over_frame, text="GAME OVER", bg='red', fg='white', font=("Helvetica", 48, "bold")).pack()
            self.master.after(5000, self.master.quit)

        self.snake.append(new_head)
        if new_head in self.foods:
            self.foods.remove(new_head)
            self.score += 1
            self.create_food()
        else:
            self.snake.pop(0)

        self.draw_elements()
        self.master.after(100, self.update)

    def update_score(self):
        self.canvas.create_text(50, 10, text=f"Score: {self.score}", fill="white", font=("Helvetica", 14), tag="score")

if __name__ == "__main__":
    root = tk.Tk()
    game = SnakeGame(root)
    root.mainloop()

inta = random.randint(1, 4)
if inta == 1:
    print("M")
elif inta == 2:
    print("PB")
elif inta == 3:
    print("CP")
elif inta == 4:
    print("CPB")