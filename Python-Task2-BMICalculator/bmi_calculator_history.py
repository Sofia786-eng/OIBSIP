
import tkinter as tk
from tkinter import messagebox, ttk
import sqlite3
from datetime import datetime


# Connect to SQLite database
try:
    connection = sqlite3.connect("bmi_history.db")
    cursor = connection.cursor()

    # Create table if it does not exist
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bmi_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            weight REAL NOT NULL,
            height REAL NOT NULL,
            bmi REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL
        )
    """)

    connection.commit()

except sqlite3.Error as error:
    messagebox.showerror("Database Error", str(error))
    raise SystemExit


# Create application window
root = tk.Tk()
root.title("BMI Calculator")
root.geometry("450x520")
root.resizable(False, False)
root.configure(bg="#F3F4F6")


# Heading
tk.Label(
    root,
    text="BMI CALCULATOR",
    font=("Arial", 20, "bold"),
    bg="#F3F4F6",
    fg="#1F2937"
).pack(pady=15)


# User name
tk.Label(
    root,
    text="Enter Your Name",
    font=("Arial", 12),
    bg="#F3F4F6"
).pack()

name_entry = tk.Entry(root, font=("Arial", 12), justify="center")
name_entry.pack(pady=6)


# Weight
tk.Label(
    root,
    text="Weight (kg)",
    font=("Arial", 12),
    bg="#F3F4F6"
).pack()

weight_entry = tk.Entry(root, font=("Arial", 12), justify="center")
weight_entry.pack(pady=6)


# Height
tk.Label(
    root,
    text="Height (metres)",
    font=("Arial", 12),
    bg="#F3F4F6"
).pack()

height_entry = tk.Entry(root, font=("Arial", 12), justify="center")
height_entry.pack(pady=6)


# Result label
result_label = tk.Label(
    root,
    text="Your BMI result will appear here",
    font=("Arial", 12, "bold"),
    bg="#F3F4F6",
    fg="#374151"
)
result_label.pack(pady=15)


# Calculate BMI and save record
def calculate_bmi():
    name = name_entry.get().strip()

    if not name:
        messagebox.showerror("Input Error", "Please enter your name.")
        return

    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get())

        if weight <= 0 or height <= 0:
            messagebox.showerror(
                "Input Error",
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

        # Save calculation in database
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        cursor.execute("""
            INSERT INTO bmi_records
            (name, weight, height, bmi, category, date)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (name, weight, height, bmi, category, date))

        connection.commit()

        messagebox.showinfo(
            "Saved",
            "Your BMI calculation has been saved successfully."
        )

    except ValueError:
        messagebox.showerror(
            "Input Error",
            "Please enter valid numeric values."
        )

    except sqlite3.Error as error:
        messagebox.showerror("Database Error", str(error))


# Display saved history
def view_history():
    history_window = tk.Toplevel(root)
    history_window.title("BMI History")
    history_window.geometry("750x350")

    tk.Label(
        history_window,
        text="BMI Calculation History",
        font=("Arial", 16, "bold")
    ).pack(pady=10)

    columns = ("Name", "Weight", "Height", "BMI", "Category", "Date")

    table = ttk.Treeview(
        history_window,
        columns=columns,
        show="headings"
    )

    for column in columns:
        table.heading(column, text=column)
        table.column(column, width=110)

    table.pack(fill="both", expand=True, padx=10, pady=10)

    try:
        cursor.execute("""
            SELECT name, weight, height, bmi, category, date
            FROM bmi_records
            ORDER BY id DESC
        """)

        records = cursor.fetchall()

        for record in records:
            table.insert("", tk.END, values=record)

        if not records:
            messagebox.showinfo(
                "History",
                "No BMI records found."
            )

    except sqlite3.Error as error:
        messagebox.showerror("Database Error", str(error))


# Display BMI trend chart
def show_bmi_chart():
    name = name_entry.get().strip()

    if not name:
        messagebox.showerror(
            "Input Error",
            "Please enter your name to view your BMI trend."
        )
        return

    try:
        import matplotlib.pyplot as plt

        # Fetch BMI records for the entered name
        cursor.execute("""
            SELECT date, bmi
            FROM bmi_records
            WHERE name = ?
            ORDER BY id ASC
        """, (name,))

        records = cursor.fetchall()

        if not records:
            messagebox.showinfo(
                "No Records",
                "No BMI history found for this name."
            )
            return

        # Separate dates and BMI values
        dates = [record[0] for record in records]
        bmi_values = [record[1] for record in records]

        # Create the chart
        plt.figure(figsize=(9, 5))

        plt.plot(
            dates,
            bmi_values,
            marker="o",
            linestyle="-",
            linewidth=2,
            markersize=7,
            label="BMI"
        )

        plt.title(f"BMI History Trend for {name}")
        plt.xlabel("Calculation Date")
        plt.ylabel("BMI Value")
        plt.xticks(rotation=45)
        plt.grid(True)
        plt.legend()

        plt.tight_layout()
        plt.show()

    except ImportError:
        messagebox.showerror(
            "Missing Library",
            "Please install matplotlib using pip."
        )

    except sqlite3.Error as error:
        messagebox.showerror(
            "Database Error",
            str(error)
        )


# Reset fields
def reset_fields():
    name_entry.delete(0, tk.END)
    weight_entry.delete(0, tk.END)
    height_entry.delete(0, tk.END)

    result_label.config(
        text="Your BMI result will appear here",
        fg="#374151"
    )


# Buttons
tk.Button(
    root,
    text="Calculate BMI & Save",
    font=("Arial", 11, "bold"),
    bg="#2563EB",
    fg="white",
    command=calculate_bmi,
    width=23
).pack(pady=6)

tk.Button(
    root,
    text="View History",
    font=("Arial", 11),
    command=view_history,
    width=23
).pack(pady=6)

tk.Button(
    root,
    text="View BMI Trend Chart",
    font=("Arial", 11),
    command=show_bmi_chart,
    width=23
).pack(pady=6)


tk.Button(
    root,
    text="Reset",
    font=("Arial", 11),
    command=reset_fields,
    width=23
).pack(pady=6)


# Close database when application closes
def close_application():
    connection.close()
    root.destroy()


root.protocol("WM_DELETE_WINDOW", close_application)

# Start application
root.mainloop()
