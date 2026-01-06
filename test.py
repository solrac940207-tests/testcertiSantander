import sys
import math

def is_prime(n):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    limit = math.isqrt(n)
    for i in range(5, limit + 1, 6):
        if n % i == 0 or n % (i + 2) == 0:
            return False
    return True

def get_valid_integer(prompt):
    while True:
        user_input = input(prompt).strip()
        if user_input.lower() == "exit":
            print("Exiting...")
            return None
        # Accept negative and positive integers only
        if user_input.lstrip('-').isdigit():
            return int(user_input)
        print("Invalid input. Please enter an integer (not a letter or symbol), or type 'exit' to quit.", file=sys.stderr)

def main():
    number = get_valid_integer("Enter a number (or type 'exit' to quit): ")
    if number is None:
        return
    if is_prime(number):
        print("Yes, that is prime.")
    else:
        print("No, that is not prime.")

if __name__ == "__main__":
    main()
