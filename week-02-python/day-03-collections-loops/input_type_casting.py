
# User Input and Type Casting

name = input("Enter your name: ")
age = int(input("Enter your age: "))

print("\nUSER INFORMATION")
print("Name:", name)
print("Age:", age)
print("Age next year:", age + 1)

# Taking numeric input
num1 = float(input("\nEnter first number: "))
num2 = float(input("Enter second number: "))

print("\nCALCULATIONS")
print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)

if num2 != 0:
    print("Division:", num1 / num2)
else:
    print("Division is not possible by zero.")

# Type conversion examples
number = 25
print("\nTYPE CONVERSION")
print("Integer to string:", str(number))
print("Integer to float:", float(number))
