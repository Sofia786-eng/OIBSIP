# BMI Calculator

## Project Overview
The BMI Calculator is a Python application that calculates Body Mass Index (BMI) using a person's weight and height. It displays the BMI value and classifies it into different categories.

This project was developed as part of the Oasis Infobyte Python Programming Internship.

## Features

### Beginner Version
- Accepts weight in kilograms.
- Accepts height in metres.
- Calculates BMI.
- Displays BMI up to two decimal places.
- Identifies BMI categories.
- Handles invalid inputs.
- Allows repeated calculations.

### GUI Version
- User-friendly graphical interface using Tkinter.
- Weight and height input fields.
- Calculate and Reset buttons.
- Colour-coded BMI categories.
- Error messages for invalid inputs.

### Advanced Version
- Accepts user names.
- Stores BMI records using SQLite.
- Displays previous BMI calculations.
- Preserves records after restarting the application.
- Displays BMI history trends using Matplotlib.

## Technologies Used
- Python
- Tkinter
- SQLite
- Matplotlib

## BMI Formula

BMI = Weight (kg) / Height (m)²

## BMI Categories
- Underweight: BMI below 18.5
- Normal: BMI from 18.5 to below 25
- Overweight: BMI from 25 to below 30
- Obese: BMI 30 or above

## Project Structure

- `bmi_calculator.py` : Beginner version
- `bmi_calculator_gui.py` : GUI version
- `bmi_calculator_history.py` : Advanced version with database and chart
- `requirements.txt` : External Python dependency
- `.gitignore` : Files excluded from Git

## Installation

Install Matplotlib:

```bash
python -m pip install -r requirements.txt
```

## How to Run

Beginner version:

```bash
python bmi_calculator.py
```

GUI version:

```bash
python bmi_calculator_gui.py
```

Advanced version:

```bash
python bmi_calculator_history.py
```

The advanced version automatically creates the SQLite database when it is first run.

## Learning Outcomes
- Python variables and data types
- Conditional statements and loops
- Exception handling
- Tkinter GUI development
- SQLite database operations
- Data visualisation using Matplotlib

## Internship
Oasis Infobyte Python Programming Internship