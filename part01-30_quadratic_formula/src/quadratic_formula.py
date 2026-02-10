# Write your solution here
# Let's take the square root of math-module in use
from math import sqrt

a = float(input())
b = float(input())
c = float(input())
discriminant = b**2 - 4*a*c
root1 = (-b + sqrt(discriminant)) / (2 * a)
root2 = (-b - sqrt(discriminant)) / (2 * a)
print(f"{root1} {root2}")

if weight < 10:
    print("для легких")
if 10 <= weight <= 50:
    print("для средних")
if weight > 50:
    print("для тяжелых")