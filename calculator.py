user_input = input("Do you want to continue? (yes/exit): ")
while user_input == "yes":
    num1 = int(input("Enter first number: "))
    operator = input("Enter operator (+, -, *, /): ")
    num2 = int(input("Enter second number: "))
    if operator == "+":
        print("Result: ",num1 + num2)
    elif operator == "-":
        print("Result: ",num1 - num2)
    elif operator == "*":
        print("Result: ",num1 * num2)
    elif operator == "/":
        if num2 == 0:
            print("division by zero")
            break
        print("Result: ",num1 / num2)
    user_input = input("Do you want to continue? (yes/exit): ")
print("Thank you for using Qurban’s Calculator!")
