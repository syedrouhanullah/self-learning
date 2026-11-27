
import tkinter as tk

Window = tk.Tk()

Window.title("Zephyx Gaming Cafe")
Window.geometry("500x400")
Window.configure(bg="black")

title = tk.Label(
    Window,
    text="Welcome To Zephyx Gaming Cafe",
    font=("Arial", 20, "bold"),
    fg="white",
    bg="black"
)

title.pack(pady=30)

name_label =tk.Label(
    Window,
    text="Enter Customer Number",
    fg="white",
    bg="black",
    font=("Arial", 12)
)

name_label.pack()

name_entry = tk.Entry(Window)

name_entry.pack(pady=10)

def show_number():
    number = name_entry.get()
    result.config(text="Customer Number: " + number)

result = tk.Label(
    Window,
    text="",
    fg="white",
    bg="black",
    font=("Arial",12)
)
result.pack(pady=30)

button= tk.Button(
    Window,
    text="Submit",
    command=show_number
)

button.pack(pady=5)
Window.mainloop()
