def max3(a,b,c):
    if a > b and a > c:
        return a
    elif b > a and b > c :
        return b
    else:
        return c
    
max = max3(1000,34,178)
print(max)
