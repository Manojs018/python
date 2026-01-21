L1 = ['A','B','C','D','E','A','B','E','B','D','B','E']

result = []

for x in L1:
    if x not in result:
        result.append(x)
        count = L1.count(x)
        result.append(count)

print(result)