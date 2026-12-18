import random
import string

def generate_password(length, use_uppercase, use_numbers, use_symbols):
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    numbers = string.digits
    symbols = string.punctuation

    selected_groups = [lowercase]

    if use_uppercase:
        selected_groups.append(uppercase)

    if use_numbers:
        selected_groups.append(numbers)

    if use_symbols:
        selected_groups.append(symbols)

    # Ensure at least one character from each selected group
    password = []

    for group in selected_groups:
        password.append(random.choice(group))

    all_characters = "".join(selected_groups)

    # Fill the remaining password length
    for i in range(length - len(password)):
        password.append(random.choice(all_characters))

    random.shuffle(password)

    return "".join(password)


print("===== RANDOM PASSWORD GENERATOR =====")

while True:
    try:
        length = int(input("\nEnter password length (minimum 8): "))

        if length < 8:
            print("Password length must be at least 8.")
            continue

        break

    except ValueError:
        print("Please enter a valid number.")


uppercase = input("Include uppercase letters? (yes/no): ").lower()
numbers = input("Include numbers? (yes/no): ").lower()
symbols = input("Include symbols? (yes/no): ").lower()

while True:
    selected_count = sum([
        uppercase == "yes",
        numbers == "yes",
        symbols == "yes"
    ])

    if selected_count >= 1:
        break

    print("Select at least one additional character type.")
    uppercase = input("Include uppercase letters? (yes/no): ").lower()
    numbers = input("Include numbers? (yes/no): ").lower()
    symbols = input("Include symbols? (yes/no): ").lower()


password = generate_password(
    length,
    uppercase == "yes",
    numbers == "yes",
    symbols == "yes"
)

print("\nYour generated password is:", password)

while True:
    choice = input("\nGenerate another password? (yes/no): ").lower()

    if choice == "yes":
        password = generate_password(
            length,
            uppercase == "yes",
            numbers == "yes",
            symbols == "yes"
        )
        print("New password:", password)

    elif choice == "no":
        print("Thank you for using Password Generator!")
        break

    else:
        print("Please enter yes or no.")
