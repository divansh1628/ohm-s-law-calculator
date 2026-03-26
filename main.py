import sys

history = []

def calculate_voltage(i, r):
    return i * r

def calculate_current(v, r):
    if r == 0:
        raise ValueError("Resistance cannot be zero")
    return v / r

def calculate_resistance(v, i):
    if i == 0:
        raise ValueError("Current cannot be zero")
    return v / i

def calculate_power(v, i):
    return v * i

def get_float_input(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a number.")

def show_history():
    if not history:
        print("\nNo calculations yet.\n")
        return
    print("\n=== Calculation History ===")
    for i, record in enumerate(history, 1):
        print(f"{i}. {record}")
    print()

def main():
    while True:
        print("\n=== Circuit Analyzer ===")
        print("1. Calculate Voltage (V = I × R)")
        print("2. Calculate Current (I = V / R)")
        print("3. Calculate Resistance (R = V / I)")
        print("4. Calculate Power (P = V × I)")
        print("5. Show History")
        print("6. Exit")

        choice = input("Enter choice: ")

        try:
            if choice == '1':
                i = get_float_input("Enter Current (A): ")
                r = get_float_input("Enter Resistance (Ω): ")
                v = calculate_voltage(i, r)
                result = f"Voltage = {v:.2f} V"
                print(result)
                history.append(result)

            elif choice == '2':
                v = get_float_input("Enter Voltage (V): ")
                r = get_float_input("Enter Resistance (Ω): ")
                i = calculate_current(v, r)
                result = f"Current = {i:.2f} A"
                print(result)
                history.append(result)

            elif choice == '3':
                v = get_float_input("Enter Voltage (V): ")
                i = get_float_input("Enter Current (A): ")
                r = calculate_resistance(v, i)
                result = f"Resistance = {r:.2f} Ω"
                print(result)
                history.append(result)

            elif choice == '4':
                v = get_float_input("Enter Voltage (V): ")
                i = get_float_input("Enter Current (A): ")
                p = calculate_power(v, i)
                result = f"Power = {p:.2f} W"
                print(result)
                history.append(result)

            elif choice == '5':
                show_history()

            elif choice == '6':
                print("Exiting...")
                sys.exit()

            else:
                print("Invalid choice!")

        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
