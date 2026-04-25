from datetime import datetime
from utils import add, subtract, multiply, divide

print("Name: Md Fahim Alom")

today = datetime.now()
print("Today's Date:", today.strftime("%Y-%m-%d"))

# Take user input
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("\nResults:")
print("Addition:", add(a, b))
print("Subtraction:", subtract(a, b))
print("Multiplication:", multiply(a, b))
print("Division:", divide(a, b))