from tkinter import *
from tkinter import messagebox

# ---------------------------- VARIABLES ------------------------------- #
timer_running = False
countdown_job = None


# ---------------------------- START TIMER ------------------------------- #
def start_timer():
    global timer_running

    if not timer_running:
        timer_running = True
        countdown()


# ---------------------------- RESET TIMER ------------------------------- #
def reset_timer(event=None):
    global time_left

    # Start timer on first key press
    start_timer()

    # Reset timer every key press
    time_left = selected_time.get()


# ---------------------------- COUNTDOWN ------------------------------- #
def countdown():
    global time_left, countdown_job, timer_running

    timer_label.config(text=f"Time Remaining: {time_left}s")

    # Delete text if timer hits 0
    if time_left <= 0:
        text_area.delete("1.0", END)

        messagebox.showwarning(
            title="Too Slow!",
            message="You stopped typing.\nAll your writing has been deleted!"
        )

        timer_running = False
        time_left = selected_time.get()

        timer_label.config(text=f"Time Remaining: {time_left}s")

        return

    # Continue countdown
    time_left -= 1
    countdown_job = window.after(1000, countdown)


# ---------------------------- UPDATE TIMER ------------------------------- #
def update_timer(value):
    global time_left

    time_left = int(value)
    timer_label.config(text=f"Time Remaining: {time_left}s")


# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("AfterType Writing App")
window.config(bg="#1e1e1e", padx=20, pady=20)

# Create IntVar AFTER window creation
selected_time = IntVar(value=10)
time_left = selected_time.get()

# Title
title_label = Label(
    text="AfterType Writing App",
    font=("Arial", 22, "bold"),
    fg="white",
    bg="#1e1e1e"
)
title_label.pack(pady=10)

# Instructions
instruction_label = Label(
    text="Start typing. Stop for too long and everything you write disappears.",
    font=("Arial", 11),
    fg="#bbbbbb",
    bg="#1e1e1e"
)
instruction_label.pack()

# ---------------- TIMER SETTINGS ---------------- #
settings_frame = Frame(window, bg="#1e1e1e")
settings_frame.pack(pady=10)

dropdown_label = Label(
    settings_frame,
    text="Delete after:",
    font=("Arial", 11),
    fg="white",
    bg="#1e1e1e"
)
dropdown_label.pack(side=LEFT, padx=5)

timer_menu = OptionMenu(
    settings_frame,
    selected_time,
    5,
    10,
    20,
    command=update_timer
)

timer_menu.config(
    font=("Arial", 10),
    bg="#333333",
    fg="white",
    width=5
)

timer_menu["menu"].config(
    bg="#333333",
    fg="white"
)

timer_menu.pack(side=LEFT)

# ---------------- TIMER DISPLAY ---------------- #
timer_label = Label(
    text=f"Time Remaining: {time_left}s",
    font=("Arial", 18, "bold"),
    fg="#ff5555",
    bg="#1e1e1e"
)
timer_label.pack(pady=10)

# ---------------- TEXT AREA ---------------- #
text_area = Text(
    width=80,
    height=20,
    font=("Courier New", 14),
    wrap=WORD,
    bg="#2b2b2b",
    fg="white",
    insertbackground="white",
    relief=FLAT
)
text_area.pack(pady=10)

# Detect typing
text_area.bind("<Key>", reset_timer)

window.mainloop()