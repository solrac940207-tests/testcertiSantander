def calculator():
    """
    A simple calculator that performs basic arithmetic operations.
    Continues until the user types 'exit' as the operation.
    """
    print("Welcome to the Calculator!")
    print("Operations available: addition, subtraction, multiplication, division")
    print("Type 'exit' to quit.\n")
    
    while True:
        # Get operation from user
        operation = input("Enter operation (addition/subtraction/multiplication/division/exit): ").strip().lower()
        
        # Check if user wants to exit
        if operation == "exit":
            print("Thank you for using the calculator. Goodbye!")
            break
        
        # Validate operation
        valid_operations = ["addition", "subtraction", "multiplication", "division"]
        if operation not in valid_operations:
            print(f"Invalid operation. Please choose from: {', '.join(valid_operations)}, or 'exit'.\n")
            continue
        
        # Get two numbers from user
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter valid numbers.\n")
            continue
        
        # Perform the operation and display result
        if operation == "addition":
            result = num1 + num2
            print(f"Result: {num1} + {num2} = {result}\n")
        elif operation == "subtraction":
            result = num1 - num2
            print(f"Result: {num1} - {num2} = {result}\n")
        elif operation == "multiplication":
            result = num1 * num2
            print(f"Result: {num1} * {num2} = {result}\n")
        elif operation == "division":
            if num1 == 0 and num2 == 0:
                print(f"Result: {num1} / {num2} = Indeterminacy\n")
            elif num2 == 0:
                print("Error: Division by zero is not allowed.\n")
            else:
                result = num1 / num2
                print(f"Result: {num1} / {num2} = {result}\n")
    
if __name__ == "__main__":
    calculator()

