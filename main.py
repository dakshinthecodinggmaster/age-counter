age_input = input("Enter your age: ")

if not age_input.isdigit():
    print("Invalid input. Age must be a positive number.")
else:
    age = int(age_input)
    if age <= 0 or age > 120:
        print("Invalid age. Please enter a realistic age between 1 and 120.")
    elif age % 2 == 0:
        print(f"Your age ({age}) is even.")
    else:
        print(f"Your age ({age}) is odd.")