import tkinter as tk
import random
import time

WIDTH = 750
HEIGHT = 500
colors = ["red", "orange", "yellow", "green", "blue"]
bricks = []
level = 1
brick_hits = {}
startspeed = [-6, -5, 5, 6]
dx = random.choice(startspeed)
dy = random.choice(startspeed) 
speed_multiplier = 1.01
brick_direction = 1

root = tk.Tk()
root.title("Breakout")
canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
canvas.pack()

ball = canvas.create_oval(365, 300, 385, 320, fill="white")
pad = canvas.create_rectangle(300, 470, 450, 480, fill="light blue")
border = canvas.create_rectangle(10, 10, 740, 490, outline="tomato")

def reset_ball():
    global dx, dy
    canvas.coords(ball, 365, 300, 385, 320) 

def create_bricks():
    global bricks, brick_hits
    canvas.delete("brick")
    bricks = []
    brick_hits = {}

    for row in range(5):
        for col in range(8):
            bx = 75 + col * 75
            by = 75 + row * 45

            if level < 3:
                color = random.choice(colors)
                brick_hits_value = 1
            else:
                color = colors[row]  
                brick_hits_value = 5 - row 

            brick = canvas.create_rectangle(bx, by, bx + 60, by + 15, fill=color, tags="brick")
            bricks.append(brick)
            brick_hits[brick] = brick_hits_value

def move_bricks():
    global brick_direction
    if level == 2:
        for brick in bricks:
            canvas.move(brick, 5 * brick_direction, 0)

        all_coords = [canvas.coords(brick) for brick in bricks]
        if any(x1 <= 10 or x2 >= WIDTH - 10 for x1, y1, x2, y2 in all_coords):
            brick_direction *= -1

        root.after(50, move_bricks)
        
def level_up():
    global dx, dy, level, startspeed, bricks
    level += 1
    print(level)
    if level > 3:
        canvas.delete(ball)
        canvas.delete(pad)
        canvas.create_text(WIDTH // 2, HEIGHT // 2, text="YOU WIN!", font=("Times New Roman", 40, "bold"), fill="green")
        return

    canvas.create_text(WIDTH // 2, HEIGHT // 2, text="LEVEL UP!", font=("Times New Roman", 35, "normal"), fill="white", tags="level_up")
    root.update()
    time.sleep(1)
    canvas.delete("level_up")

    reset_ball()
    create_bricks()
    move_ball()
    if level == 2:
        for brick in bricks:
            for i in range(10):
                canvas.move(brick, 5, 0)
        move_bricks()

def move_ball():
    global dx, dy
    canvas.move(ball, dx, dy)
    x1, y1, x2, y2 = canvas.coords(ball)
    px1, py1, px2, py2 = canvas.coords(pad)

    if x1 <= 10 or x2 >= WIDTH - 10:
        dx = -dx
    if y1 <= 10:
        dy = -dy
    if y2 >= py1 and x2 >= px1 and x1 <= px2:
        dy = -dy * speed_multiplier
    if y2 >= HEIGHT:
        root.destroy()

    ball_bbox = canvas.bbox(ball)
    hit_items = canvas.find_overlapping(*ball_bbox)

    for item in hit_items:
        if item in bricks:
            if level < 3:
                bricks.remove(item)
                canvas.delete(item)
            else:
                brick_hits[item] -= 1
                if brick_hits[item] == 0:
                    bricks.remove(item)
                    canvas.delete(item)
                else:
                    new_color = colors[5 - brick_hits[item]] 
                    canvas.itemconfig(item, fill=new_color)

            dy = -dy 
            break

    if not bricks:
        level_up()
        return

    root.after(20, move_ball)

def move_pad(event):
    if level == 1:
        canvas.coords(pad, event.x - 75, 470, event.x + 75, 480)
    else:
        canvas.coords(pad, event.x - 50, 470, event.x + 50, 480)

def check_hits():
    ball_bbox = canvas.bbox(ball)
    hit_items = canvas.find_overlapping(*ball_bbox)
    print("Overlapping:", hit_items)
    canvas.after(100, check_hits)

canvas.bind("<Motion>", move_pad)
create_bricks()
reset_ball()
move_ball()
check_hits()
root.mainloop()