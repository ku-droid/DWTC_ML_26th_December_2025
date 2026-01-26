# BUGGY CALCULATOR PROJECT
# Students: Fix each bug one by one using try-catch blocks!

def display_menu():
    print("\n" + "="*40)
    print("     SIMPLE CALCULATOR")
    print("="*40)
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. View History")
    print("6. Exit")
    print("="*40)

# TRY THIS AS INPUT: Just run the program to see this error
def add(a, b)
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

def show_history(history):
    print("\n--- Calculation History ---")
    for item in history:
        print(item)

# Main calculator function
def calculator():
    # TRY THIS AS INPUT: Run the program after fixing Bug 1
    history.append("Calculator started")
    
    while True:
        display_menu()
        
        # TRY THIS AS INPUT: 1
        choice = input("\nEnter your choice (1-6): ")
        
        if choice == '6':
            print("Thank you for using the calculator!")
            break
        
        if choice == '5':
            show_history(calculation_history)
            continue
        
        # TRY THIS AS INPUT: 10
        num1 = input("Enter first number: ")
        # TRY THIS AS INPUT: 5
        num2 = input("Enter second number: ")
        
        # TRY THIS AS INPUT: 1 (for choice)
        # TRY THIS AS INPUT: abc (for first number)
        # TRY THIS AS INPUT: 5 (for second number)
        number1 = int(num1)
        number2 = int(num2)
        
        if choice == '1':
            result = add(number1, number2)
            operation = "Addition"
        elif choice == '2':
            result = subtract(number1, number2)
            operation = "Subtraction"
        elif choice == '3':
            result = multiply(number1, number2)
            operation = "Multiplication"
        elif choice == '4':
            # TRY THIS AS INPUT: 4 (for choice)
            # TRY THIS AS INPUT: 10 (for first number)
            # TRY THIS AS INPUT: 0 (for second number)
            result = divide(number1, number2)
            operation = "Division"
        else:
            print("Invalid choice! Please select 1-6.")
            continue
        
        print(f"\nResult: {result}")
        
        # TRY THIS AS INPUT: 5 (for choice - View History)
        operations_list = ["Add", "Subtract", "Multiply", "Divide"]
        selected_operation = operations_list[int(choice)]
        
        # TRY THIS AS INPUT: 1 (for choice)
        # TRY THIS AS INPUT: 5 (for first number)
        # TRY THIS AS INPUT: 3 (for second number)
        operation_symbols = {
            '1': '+',
            '2': '-',
            '3': '*',
            '4': '/'
        }
        symbol = operation_symbols[choice + "extra"]
        
        # Store in history
        calculation_history.append(f"{number1} {symbol} {number2} = {result}")

# Initialize and run calculator
calculation_history = []
calculator()