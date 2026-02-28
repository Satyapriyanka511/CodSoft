# Simple Calculator - CLI

# User input
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Choose operation:")
print("+  Addition")
print("-  Subtraction")
print("*  Multiplication")
print("/  Division")

choice = input("Enter operation (+, -, *, /): ")

# Calculation
if choice == "+":
    result = num1 + num2
    print("Result:", result)

elif choice == "-":
    result = num1 - num2
    print("Result:", result)
    

elif choice == "*":
    result = num1 * num2
    print("Result:", result)

elif choice == "/":
    if num2 != 0:
        result = num1 / num2
        print("Result:", result)
    else:
        print("Error: Division by zero not allowed")

else:
    print("Invalid operation selected")
