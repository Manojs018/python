print("Before try block")

try:
    a = int(input("Enter a number"))
    b = int(input("Enter a number"))
    c = a // b
    print("try block executed succesfully")

except ZeroDivisionError as err:
    print(err)

else:
    print("division is:", c)