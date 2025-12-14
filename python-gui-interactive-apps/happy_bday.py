import tkinter as tk
import random

message_direction = 1
def setup():
    global balls, canvas, root, sx, sy, HEIGHT, WIDTH, message
    colors = ["red", "orange", "yellow", "light green", "cyan", "pink"]
    balls, sx, sy = [], [], []

    root = tk.Tk()
    root.config(bg="white")
    root.geometry("500x500")
    root.title("HAPPY BIRTHDAY!")

    HEIGHT, WIDTH = 500, 500
    canvas = tk.Canvas(root, bg="black", height=HEIGHT, width=WIDTH)
    canvas.pack()
    message = canvas.create_text(250, 200, text="HAPPY BIRTHDAY!", font=("Times New Roman", 20, "bold"), fill="deep pink")
    canvas.create_rectangle(10, 10, 490, 490, outline="deep pink")

    for i in range(40):
        color = random.choice(colors)
        x, y = random.randint(50, 450), random.randint(50, 450)
        ball = canvas.create_oval(x, y, x+12, y+12, fill=color)
        balls.append(ball)
        sx.append(random.choice([-6, -3, 3, 6]))
        sy.append(random.choice([-6, -3, 3, 6]))

    canvas.tag_raise(message)
    move_balls()
    move_message1()
    cycle_color()
    move_message()


def move_balls():
    for i in range(len(balls)):
        canvas.move(balls[i], sx[i], sy[i])
        x1, y1, x2, y2 = canvas.coords(balls[i])

        if x1 <= 10:
            sx[i] = abs(sx[i])
            canvas.move(balls[i], 2, 0)
        elif x2 >= WIDTH - 10:
            sx[i] = -abs(sx[i])
            canvas.move(balls[i], -2, 0)

        if y1 <= 10:
            sy[i] = abs(sy[i])
            canvas.move(balls[i], 0, 2)
        elif y2 >= HEIGHT - 10:
            sy[i] = -abs(sy[i])
            canvas.move(balls[i], 0, -2)

        for j in range(i + 1, len(balls)):
            a1, b1, a2, b2 = canvas.coords(balls[j])
            cx1 = (x1 + x2) / 2
            cy1 = (y1 + y2) / 2
            cx2 = (a1 + a2) / 2
            cy2 = (b1 + b2) / 2
            dist = ((cx2 - cx1)**2 + (cy2 - cy1)**2)**0.5
            if dist <= 20:
                sx[i], sx[j] = sx[j], sx[i]
                sy[i], sy[j] = sy[j], sy[i]
                canvas.move(balls[i], sx[i], sy[i])
                canvas.move(balls[j], sx[j], sy[j])

    root.after(20, move_balls)


def move_message():
    global message_direction
    canvas.move(message, 0, message_direction)
    y = canvas.coords(message)[1]
    if y <= 200:
        message_direction = 1
    elif y >= 300:
        message_direction = -1
    root.after(30, move_message)


def cycle_color():
    texts = ["deep pink", "hot pink", "magenta", "violet"]
    canvas.itemconfig(message, fill=random.choice(texts))
    root.after(3000, cycle_color)   


def move_message1():
    canvas.itemconfig(message, font=("Times New Roman", 25, "bold"))
    root.after(500, move_message2)


def move_message2():
    canvas.itemconfig(message, font=("Times New Roman", 20, "bold"))
    root.after(2000, move_message1)


setup()
root.mainloop()