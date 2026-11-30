
# Name: Kristine Mae M. Peralta
# Section: IV-BSIT-C
# Activity: P6 - Recursion Toolkit
# Date: November 27, 2026

# Base case: 0! and 1! both return 1.
# Recursive call: Multiply n by factorial of n - 1.
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


# Base case: The 0th Fibonacci number is 0, and the 1st is 1.
# Recursive call: Add the two previous Fibonacci numbers.
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: If n is 0 or less, return 0.
# Recursive call: Add n to the sum of numbers from 1 to n - 1.
def sum_numbers(n):
    if n <= 0:
        return 0
    return n + sum_numbers(n - 1)


# Base case: If the list is empty, return False.
# Recursive call: Search the remaining items one by one.
def search(items, target):
    if not items:
        return False
    if items[0].strip().lower() == target.strip().lower():
        return True
    return search(items[1:], target)


def main():
    while True:
        print("\n      RECURSION TOOLKIT      ")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Sum of Numbers")
        print("4. Search an Item")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            try:
                number = int(input("Enter a non-negative number: "))
                if number < 0:
                    print("\nPlease enter a non-negative number.")
                else:
                    print("Factorial:", factorial(number))
            except ValueError:
                print("Invalid input. Please enter a whole number.")

        elif choice == "2":
            try:
                number = int(input("Enter the number of Fibonacci terms: "))
                if number <= 0:
                    print("\nPlease enter a positive number.")
                else:
                    print("Fibonacci sequence:")
                    print([fibonacci(i) for i in range(number)])
                    print("Nth Fibonacci number:", fibonacci(number - 1))
            except ValueError:
                print("Invalid input. Please enter a whole number.")

        elif choice == "3":
            try:
                number = int(input("Enter a positive number: "))
                if number < 0:
                    print("\nPlease enter a non-negative number.")
                else:
                    print("Sum from 1 to", number, ":", sum_numbers(number))
            except ValueError:
                print("Invalid input. Please enter a whole number.")

        elif choice == "4":
            items = input("\nEnter items separated by commas: ").split(",")
            target = input("Enter item to search: ")

            if search(items, target):
                print(target, "was found in the list.")
            else:
                print(target, "was not found in the list.")

        elif choice == "5":
            print("\nExiting program...")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
