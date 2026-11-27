
import tkinter as tk

windows = tk.Tk()

windows.title("Zephyx Gaming Cafe")
windows.geometry("500x500")
windows.configure(bg="black")

title = tk.Label(
    windows,
    text="Welcome To Zephyx Gaming Cafe",
    font=("Arial", 20, "bold"),
    fg="white",
    bg="black"
)

title.pack(pady=20)

name_label = tk.Label(
    windows,
    text="Enter Your Name",
    font=("Arial", 12),
    fg="white",
    bg="black"
)

name_label.pack(pady=10)

name_entry = tk.Entry(
    windows,
    font=("Arial", 12)
)

name_entry.pack(pady=10)

game_label = tk.Label(
    windows,
    text="Enter Your Fav Game",
    font=("Arial", 12),
    fg="white",
    bg="black"
)

game_label.pack(pady=10)

game_entry = tk.Entry(
    windows,
    font=("Arial", 12)
)

game_entry.pack(pady=10)

result = tk.Label(
    windows,
    text="",
    font=("Arial", 12),
    fg="white",
    bg="black"
)

result.pack(pady=20)

def show_details():
    name = name_entry.get()
    game = game_entry.get()

    result.config(
        text="Welcome " + name + "!\nYour Fav Game is " + game
    )

def check_entries(event=None):
    if name_entry.get() != "" and game_entry.get() != "":
        button.config(state="normal")
    else:
        button.config(state="disabled")

def clear_details():
    name_entry.delete(0, tk.END)
    game_entry.delete(0, tk.END)
    result.config(text="")
    check_entries()

button = tk.Button(
    windows,
    text="Submit",
    command=show_details,
    font=("Arial", 12)
)

button.config(state="disabled")
button.pack(pady=10)

clear_button = tk.Button(
    windows,
    text="Clear",
    command=clear_details,
    font=("Arial", 12)
)

clear_button.pack(pady=10)

name_entry.bind("<KeyRelease>", check_entries)
game_entry.bind("<KeyRelease>", check_entries)

windows.mainloop()
