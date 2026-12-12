# Convert a temperature from Celsius to Fahrenheit.

cantigrad = int(input('Enter Celsius: '))

def celsius_to_fahrenheit(c):
    F = c * 9 / 5 + 32
    return F

print(celsius_to_fahrenheit(cantigrad))