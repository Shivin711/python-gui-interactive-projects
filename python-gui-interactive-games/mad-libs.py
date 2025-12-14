import tkinter as tk

mad = ["name", "adverb", "verb", "adverb", "verb", "noun", "noun", "adjective", "noun", "verb", "noun", "verb", "adverb", "adjective"]
idx, fix = 0, []

root = tk.Tk()
root.title("Mad Libs")
root.config(bg="black")


def generate_madlib():
    madlib.insert(tk.END, f"{fix[0]} had {fix[1]} been a terrible cook, but when his friends {fix[2]} him to make spaghetti, he took it as a personal mission. He {fix[3]} tossed noodles into a pot—without water. Smoke filled the kitchen as he dumped an entire jar of sauce straight onto the counter. The climax came when he tried to flip the spaghetti like a pancake, sending a noodle tornado flying across the room. His friends watched in stunned silence before bursting into laughter. In the end, they all ordered pizza, and Max proudly declared himself the best at finding alternative dinner solutions.")


def get_data():
    global idx
    if idx < 13:
        data = entry.get()
        fix.append(data)
        idx += 1
        print(idx)
        tell.config(text=f"Enter a {mad[idx]} below:")
    else:
        generate_madlib()
    

title = tk.Label(root, text="MAD LIBS", bg="black", fg="white", font=("Times New Roman", 14, "bold"))
tell = tk.Label(root, text=f"Enter a {mad[idx]} below:", bg="black", fg="white")
entry = tk.Entry(root)
get = tk.Button(root, text="Done...", bg="gray", fg="light gray", command=get_data)
madlib = tk.Text(root, width=75, height=10)

title.grid(row=0, column=0, sticky="ew")
tell.grid(row=1, column=0, sticky="ew")
entry.grid(row=2, column=0, padx=5, pady=5)
get.grid(row=3, column=0, padx=5, pady=5)
madlib.grid(row=4, column=0, padx=5, pady=5)

root.mainloop()