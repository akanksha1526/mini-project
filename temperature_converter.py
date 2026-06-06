# Temperature Converter: Celsius <-> Fahrenheit
# No exception handling included

# Function to convert Fahrenheit to Celsius
def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9

# Function to convert Celsius to Fahrenheit
def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32

# Get temperature from user
temperature = float(input("Enter temperature: "))

# Ask for conversion type
conversion_type = input("Select conversion type (1 for Fahrenheit to Celsius, 2 for Celsius to Fahrenheit): ")

# Perform conversion
if conversion_type == '1':
    converted = fahrenheit_to_celsius(temperature)
    print(f"Converted temperature: {converted:.2f}°C")
elif conversion_type == '2':
    converted = celsius_to_fahrenheit(temperature)
    print(f"Converted temperature: {converted:.2f}°F")
else:
    print("Invalid selection. Please choose 1 or 2.")


