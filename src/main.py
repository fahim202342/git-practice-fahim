from datetime import datetime

from utils import add, subtract, multiply, divide

# Print your name
print("Name: Md Fahim Alom")

# Print today's date
today = datetime.now()
print("Today's Date:", today.strftime("%Y-%m-%d"))

# Use calculator functions
print("Addition:", add(10, 5))
print("Subtraction:", subtract(10, 5))
print("Multiplication:", multiply(10, 5))
print("Division:", divide(10, 0))