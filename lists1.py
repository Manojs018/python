L1 = [[1,2,3,4],[1,2,3,4],[1,2,3,4]]
L2 = []

for i in range(4):
    s = []
    for j in range(3):
        r = L1[j][i]
        s.append(r)

    L2.append(s)

print("the real part is:",L2)
