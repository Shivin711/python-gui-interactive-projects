import tkinter as tk
import random
import time

WIDTH = 750
HEIGHT = 500
colors = ["red", "orange", "yellow", "light green", "cyan", "pink", "deep pink"]
saved = colors.copy()
startspeed = [-5, -4, 4, 5]
balls, score = [], 0
multiplier = 1.0

root = tk.Tk()
root.title("Pong: Player vs AI")
root.config(bg="black")
canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
canvas.grid(row=0, column=0)

# Player (bottom) and AI (top) paddles
player_pad = canvas.create_rectangle(300, 470, 450, 480, fill="light blue")
ai_pad = canvas.create_rectangle(300, 20, 450, 30, fill="dark red")

border = canvas.create_rectangle(10, 10, 740, 490, outline="tomato")

def create_ball():
    global colors, saved
    if len(colors) == 0:
        colors = saved.copy()
    color = random.choice(colors)
    colors.remove(color)
    ball = canvas.create_oval(365, 240, 385, 260, fill=color)
    dx = random.choice(startspeed)
    dy = random.choice(startspeed)
    balls.append((ball, dx, dy, False))
    root.after(random.randint(2000, 4000), create_ball)

def move_balls():
    global score, multiplier
    for i in range(len(balls)):
        ball1, dx1, dy1, touched = balls[i]
        canvas.move(ball1, dx1, dy1)
        x1, y1, x2, y2 = canvas.coords(ball1)
        px1, py1, px2, py2 = canvas.coords(player_pad)
        ax1, ay1, ax2, ay2 = canvas.coords(ai_pad)

        # Bounce off walls
        if x1 <= 10 or x2 >= WIDTH - 10:
            dx1 = -dx1
        if y1 <= 10:
            # Ball missed by AI
            canvas.create_text(WIDTH // 2, HEIGHT // 2, text="YOU WIN!", font=("Times New Roman", 35, "bold"), fill="light green")
            canvas.create_text(WIDTH // 2, HEIGHT // 2 + 50, text=f"SCORE: {score}", font=("Times New Roman", 25, "normal"), fill="white")
            root.update()
            time.sleep(3)
            root.destroy()
            return
        if y2 >= HEIGHT:
            # Ball missed by player
            canvas.create_text(WIDTH // 2, HEIGHT // 2, text="GAME OVER", font=("Times New Roman", 35, "bold"), fill="red")
            canvas.create_text(WIDTH // 2, HEIGHT // 2 + 50, text=f"SCORE: {score}", font=("Times New Roman", 25, "normal"), fill="white")
            root.update()
            time.sleep(3)
            root.destroy()
            return

        # Collision with player's paddle
        if y2 >= py1 and x2 >= px1 and x1 <= px2:
            if not touched:
                dy1 = -abs(dy1)
                score += random.choice([1, 2, 3]) * multiplier
                score = int(score)
                multiplier += 0.1
                touched = True
        # Collision with AI's paddle
        elif y1 <= ay2 and x2 >= ax1 and x1 <= ax2:
            if not touched:
                dy1 = abs(dy1)
                touched = True
        else:
            touched = False

        # Ball-ball collision
        for j in range(i + 1, len(balls)):
            ball2, dx2, dy2, touched2 = balls[j]
            a1, b1, a2, b2 = canvas.coords(ball2)
            cx1 = (x1 + x2) / 2
            cy1 = (y1 + y2) / 2
            cx2 = (a1 + a2) / 2
            cy2 = (b1 + b2) / 2
            dist = ((cx2 - cx1)**2 + (cy2 - cy1)**2)**0.5
            if dist <= 20:
                dx1, dx2 = dx2, dx1
                dy1, dy2 = dy2, dy1
                balls[j] = (ball2, dx2, dy2, touched2)

        balls[i] = (ball1, dx1, dy1, touched)

    root.after(30, move_balls)

def move_player_pad(event):
    canvas.coords(player_pad, event.x - 75, 470, event.x + 75, 480)

def move_ai_pad():
    if not balls:
        root.after(10, move_ai_pad)
        return

    # Choose the lowest (closest to AI) ball
    closest_ball = min(balls, key=lambda b: canvas.coords(b[0])[1])
    x1, y1, x2, y2 = canvas.coords(closest_ball[0])
    ball_center = (x1 + x2) / 2

    ax1, ay1, ax2, ay2 = canvas.coords(ai_pad)
    ai_center = (ax1 + ax2) / 2

    speed = 30
    if ai_center < ball_center - speed:
        canvas.move(ai_pad, speed, 0)
    elif ai_center > ball_center + speed:
        canvas.move(ai_pad, -speed, 0)

    root.after(3, move_ai_pad)

canvas.bind("<Motion>", move_player_pad)

create_ball()
move_ai_pad()
move_balls()
root.mainloop()