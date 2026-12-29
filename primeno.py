# Python code to demonstrate math.factorial()
import math
n=int(input("enter a no:"))

if n<0:
    print("factorial is not defined for negative numbers")
else:
    print("The factorial of n is : ",end="")
    print(math.factorial(n))
