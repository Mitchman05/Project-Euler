

pythagTriples = []

for m in range(1, 31):
    for n in range(1, m):
        a = m**2 - n**2
        b = 2*m*n
        c = m**2 + n**2
        if a + b + c <= 1000:
            pythagTriples.append([a, b, c])
print(pythagTriples)
    

triplesSum = [sum(triple) for triple in pythagTriples]
maxCount = 0
maxP = 0

for p in range(1001):
    count = triplesSum.count(p)
    if count > maxCount:
        maxCount = count
        maxP = p
    if p == 120:
        print(count)
print(maxP)