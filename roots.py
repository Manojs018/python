import math
a = float(input("Enter the value of a"))
b = float(input("Enter the value of b"))
c = float(input("Enter the value of c"))
root1 = (-b + math.sqrt(b ** 2 - 4 * a *c))/(2*a)
root2 = (-b - math.sqrt(b ** 2 - 4 * a *c))/(2*a)
print("Roots are",root1,root2)