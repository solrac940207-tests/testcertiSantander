def fizzbuzz(n):
    """
    Prints FizzBuzz for numbers 1 to n.
    - Numbers divisible by 3: "Fizz"
    - Numbers divisible by 5: "Buzz"
    - Numbers divisible by both 3 and 5: "FizzBuzz"
    - Otherwise: prints the number
    """
    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)


def main():
    """Main function to run FizzBuzz interactively."""
    print("Welcome to FizzBuzz!")
    print("For numbers 1 to n:")
    print("  - Divisible by 3: Fizz")
    print("  - Divisible by 5: Buzz")
    print("  - Divisible by both 3 and 5: FizzBuzz")
    print("  - Otherwise: the number itself\n")
    
    while True:
        try:
            n = input("Enter the upper limit (or 'exit' to quit): ").strip().lower()
            
            if n == "exit":
                print("Thank you for using FizzBuzz. Goodbye!")
                break
            
            n = int(n)
            
            if n < 1:
                print("Please enter a positive number greater than 0.\n")
                continue
            
            print(f"\nFizzBuzz from 1 to {n}:\n")
            fizzbuzz(n)
            print()  # Empty line for readability
            
        except ValueError:
            print("Invalid input. Please enter a valid number or 'exit'.\n")


if __name__ == "__main__":
    main()