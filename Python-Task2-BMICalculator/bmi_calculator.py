
print("================================")
print("       BMI CALCULATOR")
print("================================")

while True:
    try:
        weight = float(input("\nEnter your weight in kg: "))
        height = float(input("Enter your height in metres: "))

        if weight <= 0 or height <= 0:
            print("\nError: Values must be greater than zero.")

        else:
            bmi = weight / (height ** 2)

            if bmi < 18.5:
                category = "Underweight"
            elif bmi < 25:
                category = "Normal"
            elif bmi < 30:
                category = "Overweight"
            else:
                category = "Obese"

            print("\n----------- RESULT -----------")
            print(f"Weight   : {weight} kg")
            print(f"Height   : {height} m")
            print(f"BMI      : {bmi:.2f}")
            print(f"Category : {category}")
            print("------------------------------")

    except ValueError:
        print("\nError: Please enter valid numbers.")

    choice = input("\nCalculate again? (yes/no): ").lower()

    if choice != "yes":
        print("\nThank you for using BMI Calculator!")
        break

