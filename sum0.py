def sum0(L):

    sum = 0

    for n in L:
        if n % 10 == 0:
            sum = sum + n
    
    return sum

L = [100,200,505,550]
print(sum0(L))
