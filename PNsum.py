number_of_nos = int (input("Enter a number"))

Psum = 0
Nsum = 0
count = 0

while count < number_of_nos:
    n = int (input("Enter a number"))

    if n > 0:
        Psum = Psum + n
    else:
        Nsum = Nsum + 1

    count += 1

print("Positive sum is", Psum)
print("Negative sum is",Nsum)