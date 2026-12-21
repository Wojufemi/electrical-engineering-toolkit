
import math

def calculate_power(voltage, current, pf):
    apparent = voltage * current
    real = apparent * pf
    reactive = apparent * math.sqrt(1 - pf**2)
    return real, reactive, apparent

print("Electrical Engineering Power Calculator")

voltage = float(input("Enter voltage (V): "))
current = float(input("Enter current (A): "))
pf = float(input("Enter power factor (0-1): "))

if voltage >= 0 and current >= 0 and 0 <= pf <= 1:
    p, q, s = calculate_power(voltage, current, pf)

    print(f"Real Power: {p:.2f} W")
    print(f"Reactive Power Magnitude: {q:.2f} VAR")
    print(f"Apparent Power: {s:.2f} VA")
else:
    print("Invalid input values.")
