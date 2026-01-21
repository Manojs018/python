def div(a, b):
    if b != 0:
        c = a // b
        return c
    else:
        raise ZeroDivisionError
    
a = int(input("Enter a number"))
b = int(input("Enter a number"))

try:
    c = div(a, b)
    print(c)

except:
    print("Zero division error")
