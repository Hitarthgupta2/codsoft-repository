def calculator():
   
    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
    except ValueError:
        print("Invalid input. Please enter only numbers. Exiting program.")
        return
    print("\nSelect an operation:")
    print("  '+' for Addition")
    print("  '-' for Subtraction")
    print("  '*' for Multiplication")
    print("  '/' for Division")
    operation = input("Enter the operation choice (+, -, *, /): ")

    result = None  

    if operation == '+':
        result = num1 + num2
    elif operation == '-':
        result = num1 - num2
    elif operation == '*':
        result = num1 * num2
    elif operation == '/':
       
        if num2 == 0:
            print("\nError! Division by zero is not possible.")
        else:
            result = num1 / num2
    else:
       
        print("\nInvalid operation choice. Please select from the given options.")

    if result is not None:
        print(f"\n- Result -")
        print(f"'{num1} {operation} {num2}' = {result}")
calculator()