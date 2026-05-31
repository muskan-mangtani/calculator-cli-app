
# Calculator CLI App 

def add(a, b):           
    return a + b   

def subtract(a, b):
    return a - b

def multiply(a, b): 
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a numeric value.")

def display_menu():
    print("\n===== Calculator =====")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exit")

def main():
    while True:
        display_menu()

        operations = {
            "1": ("+", add),
            "2": ("-", subtract),
            "3": ("*", multiply),
            "4": ("/", divide),

        }
        choice = input("Enter your choice (1-5): ")

        if choice == "5":
            print("Thank you for using the calculator!")
            break

        if choice in operations:
            num1 = get_number("Enter first number: ")
            num2 = get_number("Enter second number: ")

            
                
            operator , func  = operations[choice]
            result = func(num1, num2)
            print(f"Result: {num1} {operator} {num2} = {result}")
            
        else:
            print("Invalid choice! Please select a valid option.")
if __name__ == "__main__":

    main()
