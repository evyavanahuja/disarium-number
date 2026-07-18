def is_disarium(number):
    # Convert the number to a string to easily iterate through digits
    num_str = str(number)
    total_sum = 0
    
    # Loop through each digit with its 1-based index position
    for index, digit in enumerate(num_str, start=1):
        total_sum += int(digit) ** index
        
    # Return True if the sum matches the original number, otherwise False
    return total_sum == number

def main():
    print("--- Disarium Number Checker ---")
    
    # Take input from the user
    user_input = input("Enter a positive integer to check: ").strip()
    
    # Validate that the input is actually a positive number
    if not user_input.isdigit():
        print("Please enter a valid positive whole number.")
        return
        
    num = int(user_input)
    
    # Check and display the result
    if is_disarium(num):
        print(f"\n✨ {num} is a Disarium number!")
        
        # Print the breakdown breakdown so the user sees the math
        breakdown = " + ".join(f"{d}^{i}" for i, d in enumerate(user_input, start=1))
        print(f"Math: {breakdown} = {num}")
    else:
        print(f"\n❌ {num} is NOT a Disarium number.")

if __name__ == "__main__":
    main()