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

def main():
    n = int(input("Enter a number: "))
    if is_prime(n):
        print("Yes, that is prime.")
    else:
        print("No, that is not prime.")

if __name__ == "__main__":
    main()
