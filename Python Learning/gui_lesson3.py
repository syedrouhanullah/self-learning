import tkinter as tk

windows = tk.Tk()

windows.title("Zephyx Gaming Cafe")
windows.geometry("500x600")
windows.configure(bg="black")

title = tk.Label(
    windows,
    text="ZEphyx Gaming Cafe",
    font=("Arial", 22, "bold"),
    fg="white",
    bg="black"
)

title.pack(pady=20)

subtitle = tk.Label(
    windows,
    text="Gaming Cafe Registration",
    font=("Arial", 14),
    fg="white",
    bg="black"
)

subtitle.pack(pady=5)

name_label = tk.Label(
    windows,
    text="Enter Your Name",
    font=("Arial", 12),
    fg="white",
    bg="black"
)

name_label.pack(pady=5)

name_entry = tk.Entry(
    windows,
    font=("Arial", 12)
)

name_entry.pack(pady=5)

game_label = tk.Label(
    windows,
    text="Enter Your Favourite Game",
    font=("Arial", 12),
    fg="white",
    bg="black"
)

game_label.pack(pady=5)

game_entry = tk.Entry(
    windows,
    font=("Arial", 12)
)

game_entry.pack(pady=5)

hours_label = tk.Label(
    windows,
    text="Enter Gaming Hours",
    font=("Arial", 12),
    fg="white",
    bg="black"
)

hours_label.pack(pady=5)

hours_entry = tk.Entry(
    windows,
    font=("Arial", 12)
)

hours_entry.pack(pady=5)

result = tk.Label(
    windows,
    text="",
    font=("Arial", 12),
    fg="white",
    bg="black"
)

result.pack(pady=15)


def check_entries(event=None):
    name = name_entry.get()
    game = game_entry.get()
    hours = hours_entry.get()

    if name != "" and game != "" and hours != "":
        submit_button.config(state="normal")
    else:
        submit_button.config(state="disabled")


def show_details():
    name = name_entry.get()
    game = game_entry.get()
    hours = hours_entry.get()

    result.config(
        text="Welcome " + name + "!\n"
        + "Favourite Game: " + game + "\n"
        + "Gaming Hours: " + hours
    )


def calculate_bill():
    name = name_entry.get()
    game = game_entry.get()
    hours = hours_entry.get()

    if name == "" or game == "" or hours == "":
        result.config(text="Please fill all fields")
    else:
        hours = int(hours)

        rate = 300
        total = hours * rate

        result.config(
            text="Customer: " + name + "\n"
            + "Game: " + game + "\n"
            + "Hours: " + str(hours) + "\n"
            + "Rate Per Hour: " + str(rate) + "\n"
            + "Total Bill: " + str(total) + " PKR"
        )


def clear_details():
    name_entry.delete(0, tk.END)
    game_entry.delete(0, tk.END)
    hours_entry.delete(0, tk.END)

    result.config(text="")

    check_entries()


def show_welcome():
    result.config(
        text="Welcome to Zephyx Gaming Cafe!"
    )


def show_cafe_info():
    result.config(
        text="Zephyx Gaming Cafe\n"
        + "Enjoy your favourite games!\n"
        + "Rate: 300 PKR per hour"
    )


submit_button = tk.Button(
    windows,
    text="Submit Details",
    command=show_details,
    font=("Arial", 12)
)

submit_button.config(state="disabled")
submit_button.pack(pady=5)

bill_button = tk.Button(
    windows,
    text="Calculate Bill",
    command=calculate_bill,
    font=("Arial", 12)
)

bill_button.pack(pady=5)

clear_button = tk.Button(
    windows,
    text="Clear",
    command=clear_details,
    font=("Arial", 12)
)

clear_button.pack(pady=5)

welcome_button = tk.Button(
    windows,
    text="Welcome",
    command=show_welcome,
    font=("Arial", 12)
)

welcome_button.pack(pady=5)

info_button = tk.Button(
    windows,
    text="Cafe Info",
    command=show_cafe_info,
    font=("Arial", 12)
)

info_button.pack(pady=5)

name_entry.bind("<KeyRelease>", check_entries)
game_entry.bind("<KeyRelease>", check_entries)
hours_entry.bind("<KeyRelease>", check_entries)

windows.mainloop()