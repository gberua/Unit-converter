print("=== Engineering Unit Converter ===")
print("Choose what you want to calculate:")
print("1. Voltage (V)")
print("2. Current (I)")
print("3. Resistance (R)")
print("4. Power (P)")

choice = input("Enter choice (1-4): ")

if choice == "1":
    I = float(input("Enter current (A): "))
    R = float(input("Enter resistance (Ohms): "))
    V = I * R
    print(f"Voltage = {V} V")

elif choice == "2":
    V = float(input("Enter voltage (V): "))
    R = float(input("Enter resistance (Ohms):"))
    I = V / R
    print(f"Current = {I} A")

elif choice == "3":
    V = float(input("Enter voltage (V): "))
    I = float(input("Enter current (A): "))
    R = V / I
    print(f"Resistance = {R} ohms")

elif choice == "4":
    V = float(input("Enter voltage (V): "))
    I = float(input("Enter current (A): "))
    P = V * I
    print(f"Power = {P} W")

else:
    print("Invalid choice")
