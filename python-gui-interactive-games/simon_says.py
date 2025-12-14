import tkinter as tk
import random

root = tk.Tk()
root.title("Simon Says")
root.config(bg="black")

all = ["red", "blue", "green"]
rb = ["red", "blue"]
gb = ["green", "blue"]
rg = ["red", "green"]
color = random.choice(all)
chosen = []
max, idx, guess = 4, 0, 0

def check_victory():
    global max, idx
    if len(chosen) == 0:
        title.config(text="~~~~~NEXT ROUND~~~~~")
        idx = 0
        max += 1
        root.after(1000, change_color, title)

def cred():
    if guess == 1:
        if chosen[0] == "red":
            del chosen[0]
        else:
            print("GAME OVER!")
            exit()
        check_victory()

def cblue():
    if guess == 1:
        if chosen[0] == "blue":
            del chosen[0]
        else:
            print("GAME OVER!")
            exit()
        check_victory()

def cgreen():
    if guess == 1:
        if chosen[0] == "green":
            del chosen[0]
        else:
            print("GAME OVER!")
            exit()
        check_victory()

def change_color(label):
    global idx, max, color, guess
    guess = 0
    label.config(text="Watch the colors change!")
    print(f"{idx} out of {max}")
    if color == "red":
        color = random.choice(gb)
    elif color == "blue":
        color = random.choice(rg)
    elif color == "green":
        color = random.choice(rb)

    idx += 1
    if idx < max:
        root.after(1000, change_color, title)
    else:
        print(chosen)
        label.config(bg="black", text="Click buttons in the right sequence!")
        guess = 1

    if not len(chosen) == max - 1:
        print(color)
        label.config(bg=color)
        chosen.append(color)

title = tk.Label(root, text="Watch the colors change!", bg="black", fg="white")
title.grid(row=0, column=0, columnspan=3, sticky="nsew")

red = tk.Button(root, text="      ", bg="red", command=cred)
red.grid(row=1, column=0)

blue = tk.Button(root, text="      ", bg="blue", command=cblue)
blue.grid(row=1, column=1)

green = tk.Button(root, text="      ", bg="green", command=cgreen)
green.grid(row=1, column=2)

root.after(1000, change_color, title)
root.mainloop()