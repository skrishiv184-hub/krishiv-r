def factorial(n: int) -> int:
    """Return n! for a non-negative integer n."""
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

def main():
    try:
        n = int(input("Enter a non-negative integer: ").strip())
    except ValueError:
        print("That's not an integer.")
        return

    if n < 0:
        print("Factorial is not defined for negative numbers.")
        return

    print(f"{n}! = {factorial(n)}")

if __name__ == "__main__":
    main()