#!/usr/bin/env python3
"""
Temperature Converter
Supports conversions between:
- Celsius (C)
- Fahrenheit (F)
- Kelvin (K)

User selects the scale to convert from and to.
Input is validated to avoid invalid Kelvin temperatures (< 0).
"""

def c_to_f(c):
    return (c * 9/5) + 32

def f_to_c(f):
    return (f - 32) * 5/9

def c_to_k(c):
    return c + 273.15

def k_to_c(k):
    return k - 273.15

def f_to_k(f):
    return c_to_k(f_to_c(f))

def k_to_f(k):
    return c_to_f(k_to_c(k))

def get_temperature_input(scale):
    """Ask user for a valid numeric temperature for the given scale."""
    while True:
        try:
            value = float(input(f"Enter temperature in {scale}: "))
            if scale == "Kelvin" and value < 0:
                print("Kelvin cannot be negative. Try again.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")

def choose_scale(prompt):
    """Let the user choose C, F, or K."""
    scales = {"c": "Celsius", "f": "Fahrenheit", "k": "Kelvin"}
    while True:
        choice = input(prompt).strip().lower()
        if choice in scales:
            return choice
        print("Invalid choice. Please enter C, F, or K.")

def convert_temperature(value, from_scale, to_scale):
    """Perform the correct temperature conversion."""
    if from_scale == to_scale:
        return value

    if from_scale == "c":
        if to_scale == "f": return c_to_f(value)
        if to_scale == "k": return c_to_k(value)

    if from_scale == "f":
        if to_scale == "c": return f_to_c(value)
        if to_scale == "k": return f_to_k(value)

    if from_scale == "k":
        if to_scale == "c": return k_to_c(value)
        if to_scale == "f": return k_to_f(value)

def main():
    print("=== Temperature Converter ===")

    while True:
        print("\nConvert From:")
        from_scale = choose_scale("Choose scale (C/F/K): ")

        print("\nConvert To:")
        to_scale = choose_scale("Choose target scale (C/F/K): ")

        value = get_temperature_input({"c": "Celsius", "f": "Fahrenheit", "k": "Kelvin"}[from_scale])
        result = convert_temperature(value, from_scale, to_scale)

        print(f"\nResult: {value} {from_scale.upper()} → {result:.2f} {to_scale.upper()}")

        again = input("\nConvert another? (y/n): ").strip().lower()
        if again not in ("y", "yes"):
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()
