from utils import square, is_even, celsius_to_fahrenheit

try:
    n = float(input("Enter a number: "))
    print(f"Square of {n}: {square(n)}")
    if is_even(int(n)):
        print(f"{int(n)} is even")
    else:
        print(f"{int(n)} is odd")
    print(f"{n}C in Fahrenheit: {celsius_to_fahrenheit(n)}F")
except ValueError:
    print("Please enter a valid number.")
