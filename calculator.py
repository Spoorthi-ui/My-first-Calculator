import tkinter as tk

root = tk.Tk()
root.title("Responsive Calculator")
root.minsize(280, 400)

current_theme = "dark"

themes = {
    "dark": {
        "bg": "#585887",
        "display_bg": "#0d0d32",
        "btn_bg": "#1d1d41",
        "operator_bg": "#ff9500",
        "equal_bg": "#8B8836",
        "clear_bg": "#ff5c5c",
        "fg": "white"
    },
    "light": {
        "bg": "#f4f4f4",
        "display_bg": "#ffffff",
        "btn_bg": "#e0e0e0",
        "operator_bg": "#ff9500",
        "equal_bg": "#4CAF50",
        "clear_bg": "#ff5c5c",
        "fg": "black"
    }
}

def apply_theme():
    theme = themes[current_theme]
    root.config(bg=theme["bg"])
    display.config(bg=theme["display_bg"], fg=theme["fg"], insertbackground=theme["fg"])
    theme_button.config(bg=theme["operator_bg"], fg="white")

    for btn in buttons_list:
        text = btn["text"]
        if text == "C":
            btn.config(bg=theme["clear_bg"], fg="white")
        elif text == "=":
            btn.config(bg=theme["equal_bg"], fg="white")
        elif text in ['/', '*', '-', '+']:
            btn.config(bg=theme["operator_bg"], fg="white")
        else:
            btn.config(bg=theme["btn_bg"], fg=theme["fg"])

def toggle_theme():
    global current_theme
    current_theme = "light" if current_theme == "dark" else "dark"
    apply_theme()

# Display
display = tk.Entry(root, font=("Arial", 22), bd=0, justify="right")
display.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=10, pady=15, ipady=15)

def press(value):
    display.insert(tk.END, value)

def clear_display():
    display.delete(0, tk.END)

def calculate(event=None):
    try:
        result = eval(display.get())
        display.delete(0, tk.END)
        display.insert(tk.END, result)
    except:
        display.delete(0, tk.END)
        display.insert(tk.END, "Error")

# Keyboard support
def key_event(event):
    key = event.char
    if key in "0123456789+-*/.":
        press(key)
    elif event.keysym == "Return":
        calculate()
    elif event.keysym == "BackSpace":
        display.delete(len(display.get())-1, tk.END)
    elif event.keysym == "Escape":
        clear_display()

root.bind("<Key>", key_event)

buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', 'C', '=', '+'
]

buttons_list = []

row = 1
col = 0

for btn in buttons:

    if btn == 'C':
        action = clear_display
    elif btn == '=':
        action = calculate
    else:
        action = lambda b=btn: press(b)

    button = tk.Button(
        root,
        text=btn,
        font=("Arial", 16, "bold"),
        bd=0,
        command=action
    )

    button.grid(row=row, column=col, sticky="nsew", padx=5, pady=5)
    buttons_list.append(button)

    col += 1
    if col > 3:
        col = 0
        row += 1

# Make rows & columns expandable
for i in range(6):
    root.grid_rowconfigure(i, weight=1)

for i in range(4):
    root.grid_columnconfigure(i, weight=1)

# Theme button
theme_button = tk.Button(root, text="Toggle Theme", command=toggle_theme)
theme_button.grid(row=6, column=0, columnspan=4, sticky="nsew", padx=10, pady=10)

root.grid_rowconfigure(6, weight=1)

apply_theme()

root.mainloop()