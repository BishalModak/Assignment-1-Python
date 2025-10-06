def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error! Division by zero is not allowed."
    else:
        return x / y

def modulus(x, y):
    if y == 0:
        return "Error! Modulus by zero is not allowed."
    else:
        return x % y


print("Select operation:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
print("5. Modulus")

choice = input("Enter choice (1/2/3/4/5): ")

try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == '1':
        print(f"{num1} + {num2} = {add(num1, num2)}")
    elif choice == '2':
        print(f"{num1} - {num2} = {subtract(num1, num2)}")
    elif choice == '3':
        print(f"{num1} * {num2} = {multiply(num1, num2)}")
    elif choice == '4':
        result = divide(num1, num2)
        print(f"{num1} / {num2} = {result}" if isinstance(result, float) else result)
    elif choice == '5':
        result = modulus(num1, num2)
        print(f"{num1} % {num2} = {result}" if isinstance(result, float) else result)
    else:
        print("Invalid choice! Please select from 1 to 5.")

except ValueError:
    print("Invalid input! Please enter numeric values.")
