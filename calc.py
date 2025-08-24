# Basic Calculator Program

# 1) Get inputs (input() returns text, so we convert to float)
num1 = float(input("Enter the first number: "))
op = input("Enter operation (+, -, *, /): ").strip()
num2 = float(input("Enter the second number: "))

# 2) Compute based on the operator
result = None

if op == '+':
    result = num1 + num2
elif op == '-':
    result = num1 - num2
elif op == '*':
    result = num1 * num2
elif op == '/':
    if num2 == 0:
        print("Error: Division by zero is not allowed.")
    else:
        result = num1 / num2
else:
    print("Error: Invalid operation. Use +, -, *, or /.")

# 3) Print the result if we computed one
if result is not None:
    print(f"{num1} {op} {num2} = {result}")
