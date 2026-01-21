n = int(input("Enter a number"))
counter = 0

while(n > 10):
    n = n // 10
    counter += 1
print("Number of digits are",counter)
