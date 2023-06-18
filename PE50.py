import math

p = []
maxSequenceLength = 21

for i in range(2, 10**6):
    for j in p:
        if i % j == 0:
            break
    else: 
        p.append(i)

numPrimes = len(p)

for i in range(numPrimes):
    for j in range(i + maxSequenceLength, numPrimes, 2):
        primeSum = sum(p[k-1] for k in range(i, j))
        if primeSum not in p:
            continue
        maxSequenceLength = j - i

print(maxSequenceLength)

