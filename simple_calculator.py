# simple_calculator.py - Client 24

def launch_calculator():
    print("⚓⚓⚓⚓⚓")
    print("Basic Micro-Architecture Numerical Calculator")
    print("⚓⚓⚓⚓⚓")
    
    while True:
        print("\nOperations Console Index:\n1. Addition (+)\n2. Subtraction (-)\n3. Multiplication (*)\n4. Division (/)\n5. Terminate")
        action_flag = input("Select operation item row number (1-5): ").strip()
        if action_flag == '5':
            print("Calculator process safely disconnected.")
            break
        valid_options = ['1', '2', '3', '4']
        
        if action_flag not in valid_options:
            print("Selection error index bounds exception. Choose accurately.")
            continue
            
        try:
            val_first = float(input("Enter the first math digit element: "))
            val_second = float(input("Enter the second math digit element: "))
            
            if action_flag == '1':
                computation = val_first + val_second
                print(f"Computed Calculation: {val_first} + {val_second} = {computation}")
            elif action_flag == '2':
                computation = val_first - val_second
                print(f"Computed Calculation: {val_first} - {val_second} = {computation}")
            elif action_flag == '3':
                computation = val_first * val_second
                print(f"Computed Calculation: {val_first} * {val_second} = {computation}")
            elif action_flag == '4':
                if val_second == 0:
                    print("Mathematical Exception Handled: Division by zero is undefined.")
                else:
                    computation = val_first / val_second
                    print(f"Computed Calculation: {val_first} / {val_second} = {computation}")
                    
        except ValueError:
            print("Formatting Error Block: Alphabetical strings cannot be mathematically computed.")

if __name__ == '__main__':
    launch_calculator()
