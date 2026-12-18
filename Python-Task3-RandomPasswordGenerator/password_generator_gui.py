
import tkinter as tk
from tkinter import ttk, messagebox
import string
import secrets


# Store the last five generated passwords
password_history = []

# Main window
root = tk.Tk()
root.title("Secure Password Generator")
root.geometry("550x650")
root.resizable(False, False)
root.configure(bg="#f4f4f4")

# Heading
heading = tk.Label(
    root,
    text="Secure Password Generator",
    font=("Arial", 20, "bold"),
    bg="#f4f4f4",
    fg="#222222"
)
heading.pack(pady=20)

# Password length
length_label = tk.Label(
    root,
    text="Password Length",
    font=("Arial", 11, "bold"),
    bg="#f4f4f4"
)
length_label.pack()

length_var = tk.IntVar(value=12)

length_spinbox = tk.Spinbox(
    root,
    from_=8,
    to=128,
    textvariable=length_var,
    width=10,
    font=("Arial", 12)
)
length_spinbox.pack(pady=8)

# Character selection
options_label = tk.Label(
    root,
    text="Choose Character Types",
    font=("Arial", 11, "bold"),
    bg="#f4f4f4"
)
options_label.pack(pady=10)

lowercase_var = tk.BooleanVar(value=True)
uppercase_var = tk.BooleanVar(value=True)
numbers_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=True)

options_frame = tk.Frame(root, bg="#f4f4f4")
options_frame.pack()

tk.Checkbutton(
    options_frame, text="Lowercase (a-z)",
    variable=lowercase_var, bg="#f4f4f4"
).grid(row=0, column=0, sticky="w", padx=10, pady=5)

tk.Checkbutton(
    options_frame, text="Uppercase (A-Z)",
    variable=uppercase_var, bg="#f4f4f4"
).grid(row=0, column=1, sticky="w", padx=10, pady=5)

tk.Checkbutton(
    options_frame, text="Numbers (0-9)",
    variable=numbers_var, bg="#f4f4f4"
).grid(row=1, column=0, sticky="w", padx=10, pady=5)

tk.Checkbutton(
    options_frame, text="Symbols (!@#)",
    variable=symbols_var, bg="#f4f4f4"
).grid(row=1, column=1, sticky="w", padx=10, pady=5)

# Exclude confusing characters
exclude_var = tk.BooleanVar(value=False)

tk.Checkbutton(
    root,
    text="Exclude confusing characters (O, 0, I, l)",
    variable=exclude_var,
    bg="#f4f4f4"
).pack(pady=12)

# Password display
password_var = tk.StringVar()

password_entry = tk.Entry(
    root,
    textvariable=password_var,
    font=("Consolas", 13),
    width=35,
    justify="center",
    state="readonly"
)
password_entry.pack(pady=10)


def generate_password():
    try:
        length = int(length_var.get())

        if length < 8 or length > 128:
            messagebox.showerror(
                "Invalid Length",
                "Password length must be between 8 and 128."
            )
            return

    except (ValueError, tk.TclError):
        messagebox.showerror(
            "Invalid Input",
            "Please enter a valid password length."
        )
        return

    # Character groups
    groups = []

    if lowercase_var.get():
        groups.append(string.ascii_lowercase)

    if uppercase_var.get():
        groups.append(string.ascii_uppercase)

    if numbers_var.get():
        groups.append(string.digits)

    if symbols_var.get():
        groups.append(string.punctuation)

    if not groups:
        messagebox.showwarning(
            "Selection Required",
            "Please select at least one character type."
        )
        return

    # Exclude confusing characters if selected
    if exclude_var.get():
        confusing = "O0Il"

        groups = [
            "".join(char for char in group if char not in confusing)
            for group in groups
        ]

    # Check that no selected group became empty
    if any(not group for group in groups):
        messagebox.showerror(
            "Invalid Selection",
            "One selected character group has no available characters."
        )
        return

    if length < len(groups):
        messagebox.showerror(
            "Invalid Length",
            "Password length is too short for your selections."
        )
        return

    # Guarantee at least one character from every selected group
    password = [
        secrets.choice(group) for group in groups
    ]

    all_characters = "".join(groups)

    # Fill the remaining length securely
    for _ in range(length - len(password)):
        password.append(secrets.choice(all_characters))

    # Securely shuffle the password
    secrets.SystemRandom().shuffle(password)

    generated_password = "".join(password)

    password_var.set(generated_password)

    # Keep only the latest five passwords
    password_history.insert(0, generated_password)
    del password_history[5:]

    update_history()
    check_strength(generated_password)

def check_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1

    if len(password) >= 12:
        score += 1

    if len(password) >= 16:
        score += 1

    if any(char.islower() for char in password):
        score += 1

    if any(char.isupper() for char in password):
        score += 1

    if any(char.isdigit() for char in password):
        score += 1

    if any(char in string.punctuation for char in password):
        score += 1

    if score <= 3:
        strength = "Weak"
        color = "red"
    elif score <= 5:
        strength = "Moderate"
        color = "orange"
    else:
        strength = "Strong"
        color = "green"

    strength_label.config(
        text="Password Strength: " + strength,
        fg=color
    )    
def copy_password():
    password = password_var.get()

    if not password:
        messagebox.showwarning(
            "No Password",
            "Generate a password first."
        )
        return

    root.clipboard_clear()
    root.clipboard_append(password)
    root.update()

    messagebox.showinfo(
        "Copied",
        "Password copied to clipboard!"
    )


def update_history():
    history_list.delete(0, tk.END)

    for password in password_history:
        history_list.insert(tk.END, password)


def clear_history():
    password_history.clear()
    update_history()
    messagebox.showinfo("History", "Password history cleared.")


# Buttons
button_frame = tk.Frame(root, bg="#f4f4f4")
button_frame.pack(pady=15)

ttk.Button(
    button_frame,
    text="Generate Password",
    command=generate_password
).grid(row=0, column=0, padx=8)

ttk.Button(
    button_frame,
    text="Copy Password",
    command=copy_password
).grid(row=0, column=1, padx=8)

# Strength indicator
strength_label = tk.Label(
    root,
    text="Password Strength: Not generated",
    font=("Arial", 11, "bold"),
    bg="#f4f4f4",
    fg="#333333"
)
strength_label.pack(pady=8)

# History section
history_label = tk.Label(
    root,
    text="Recent Password History (Last 5)",
    font=("Arial", 11, "bold"),
    bg="#f4f4f4"
)
history_label.pack(pady=8)

history_list = tk.Listbox(
    root,
    width=48,
    height=5,
    font=("Consolas", 10)
)
history_list.pack(pady=5)

ttk.Button(
    root,
    text="Clear History",
    command=clear_history
).pack(pady=8)

# Start application
root.mainloop()
