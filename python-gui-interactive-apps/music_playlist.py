import tkinter as tk

root = tk.Tk()
root.title("GUI Music Playlist")

song_list = ["Song1", "Song2", "Song3", "Song4", "Song5"]

def add_song():
    selection = songbox.curselection()
    if selection:
        index = selection[0]
        value = songbox.get(index)
        playbox.insert(tk.END, value)

def remove_song():
    selection = playbox.curselection()
    for index in reversed(selection):  
        playbox.delete(index)

songtitle = tk.Label(root, text="Song Library")
songbox = tk.Listbox(root, selectmode=tk.SINGLE)
songscroll = tk.Scrollbar(root)
songbox.config(yscrollcommand=songscroll.set)
songscroll.config(command=songbox.yview)
add = tk.Button(root, text="Add Song", command=add_song)

songtitle.grid(row=0, column=0)
songbox.grid(row=1, column=0, sticky="ns")
songscroll.grid(row=1, column=1, sticky="ns")
add.grid(row=2, column=0)

playtitle = tk.Label(root, text="Playlist")
playbox = tk.Listbox(root)
playscroll = tk.Scrollbar(root)
playbox.config(yscrollcommand=playscroll.set)
playscroll.config(command=playbox.yview)
rem = tk.Button(root, text="Remove Song", command=remove_song)

playtitle.grid(row=0, column=2)
playbox.grid(row=1, column=2, sticky="ns")
playscroll.grid(row=1, column=3, sticky="ns")
rem.grid(row=2, column=2)

for i in range(5):
    songbox.insert(tk.END, song_list[i])

root.mainloop()