while True:
    try:
        age_str = input("Please enter your age: ")
        age = int(age_str) # Attempt to convert input to an integer

        # If the conversion to integer is successful, check if it's odd or even
        if age % 2 == 0:
            print(f"Your age ({age}) is an even number.")
        else:
            print(f"Your age ({age}) is an odd number.")
        
        break # Exit the loop if the input was a valid integer and processed

    except ValueError:
        # This block executes if int(age_str) fails (e.g., for decimals, letters, or special characters)
        print("Invalid input! Please enter a whole number for your age (e.g., 25, not 25.5 or 'abc').")