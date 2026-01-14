# Task 1: Calculate Factorial Using a Function
def factorial(n):
    """
    This function calculates the factorial of a number using a loop.
    """
    if n < 0:
        return "Factorial is not defined for negative numbers"

    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


# Taking input from the user
number = int(input("Enter a number: "))

# Calling the function and printing the result
print("Factorial of", number, "is:", factorial(number))
