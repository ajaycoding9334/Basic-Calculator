# Basic Calculator in Python

# Step 1: User se Input
num1 = float(input("Enter the first number :"))
num2 = float(input("Enter the second number :"))

# Step 2: Operation choose karna

print("Choose operation :")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

choice = input("Enter Your choice(1/2/3/4):")

# Condition Check

if choice == '1':
    print("Result:", num1 + num2)
elif choice == '2':
    print("Result:", num1 - num2)
elif choice == '3':
    print("Result:", num1 * num2)
elif choice == '4':
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Error: Division by zero not allowed")
else: 
    print("Invalid Input")