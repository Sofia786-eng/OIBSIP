
import tkinter as tk
from tkinter import messagebox

# Create the main application window
root = tk.Tk()
root.title("BMI Calculator")
root.geometry("420x450")
root.resizable(False, False)
root.configure(bg="#F3F4F6")

# Heading
heading = tk.Label(
    root,
    text="BMI CALCULATOR",
    font=("Arial", 20, "bold"),
    bg="#F3F4F6",
    fg="#1F2937"
)
heading.pack(pady=20)

# Weight input
weight_label = tk.Label(
    root,
    text="Enter Weight (kg)",
    font=("Arial", 12),
    bg="#F3F4F6"
)
weight_label.pack()

weight_entry = tk.Entry(
    root,
    font=("Arial", 12),
    justify="center"
)
weight_entry.pack(pady=8)

# Height input
height_label = tk.Label(
    root,
    text="Enter Height (metres)",
    font=("Arial", 12),
    bg="#F3F4F6"
)
height_label.pack()

height_entry = tk.Entry(
    root,
    font=("Arial", 12),
    justify="center"
)
height_entry.pack(pady=8)

# Result display
result_label = tk.Label(
    root,
    text="Your BMI result will appear here",
    font=("Arial", 12, "bold"),
    bg="#F3F4F6",
    fg="#374151"
)
result_label.pack(pady=20)


# BMI calculation function
def calculate_bmi():
    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get())

        if weight <= 0 or height <= 0:
            messagebox.showerror(
                "Invalid Input",
                "Weight and height must be greater than zero."
            )
            return

        bmi = weight / (height ** 2)

        if bmi < 18.5:
            category = "Underweight"
            color = "#2563EB"

        elif bmi < 25:
            category = "Normal"
            color = "#15803D"

        elif bmi < 30:
            category = "Overweight"
            color = "#D97706"

        else:
            category = "Obese"
            color = "#DC2626"

        result_label.config(
            text=f"Your BMI: {bmi:.2f}\nCategory: {category}",
            fg=color
        )

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter valid numeric values."
        )


# Reset function
def reset_fields():
    weight_entry.delete(0, tk.END)
    height_entry.delete(0, tk.END)
    result_label.config(
        text="Your BMI result will appear here",
        fg="#374151"
    )


# Calculate button
calculate_button = tk.Button(
    root,
    text="Calculate BMI",
    font=("Arial", 12, "bold"),
    bg="#2563EB",
    fg="white",
    command=calculate_bmi,
    width=18
)
calculate_button.pack(pady=8)

# Reset button
reset_button = tk.Button(
    root,
    text="Reset",
    font=("Arial", 11),
    command=reset_fields,
    width=18
)
reset_button.pack(pady=5)

# Start the application
root.mainloop()
