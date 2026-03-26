def calculate_voltage(current, resistance):
    return current * resistance

def calculate_current(voltage, resistance):
    return voltage / resistance

def calculate_resistance(voltage, current):
    return voltage / current

def main():
    print("=== Ohm's Law Calculator ===")
    print("1. Calculate Voltage (V)")
    print("2. Calculate Current (I)")
    print("3. Calculate Resistance (R)")

    choice = input("Enter your choice (1/2/3): ")

    if choice == '1':
        i = float(input("Enter Current (I in Amperes): "))
        r = float(input("Enter Resistance (R in Ohms): "))
        v = calculate_voltage(i, r)
        print(f"Voltage (V) = {v} Volts")

    elif choice == '2':
        v = float(input("Enter Voltage (V in Volts): "))
        r = float(input("Enter Resistance (R in Ohms): "))
        i = calculate_current(v, r)
        print(f"Current (I) = {i} Amperes")

    elif choice == '3':
        v = float(input("Enter Voltage (V in Volts): "))
        i = float(input("Enter Current (I in Amperes): "))
        r = calculate_resistance(v, i)
        print(f"Resistance (R) = {r} Ohms")

    else:
        print("Invalid choice!")

if __name__ == "__main__":
    main()
