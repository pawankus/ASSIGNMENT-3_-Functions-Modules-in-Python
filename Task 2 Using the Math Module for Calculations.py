# Task 2 Using the Math Module for Calculations

import math

# Taking input from the user
num = float(input("Enter a number: "))

# Calculations using math module
square_root = math.sqrt(num)
natural_log = math.log(num)       # log base e
sine_value = math.sin(num)        # num in radians

# Displaying results
print("Square root of", num, "is:", square_root)
print("Natural logarithm of", num, "is:", natural_log)
print("Sine of", num, "radians is:", sine_value)

