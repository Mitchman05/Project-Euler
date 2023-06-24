import math

def sieveoferatosthenes_dict(n):
    max = n+1
    d = dict()
    for i in range(2, max): d[i] = True

    for i in d:
        factors = range(i,max, i)
        for f in factors[1:]:
            d[f] = False
    lst = [i for i in d if d[i]==True]
    return lst

p = sieveoferatosthenes_dict(10**7)
'''
for i in range(2, 10**7):
    for j in p:
        if i % j == 0:
            break
    else: 
        p.append(i)
'''
numPrimes = len(p)

def maximalPrime():
    for i in range(numPrimes, 1, -1):
        for j in range(numPrimes - i):
            primeSum = sum(p[k + j] for k in range(i))
            if primeSum in p:
                return primeSum
            
print(maximalPrime())

