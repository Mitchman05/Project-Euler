import sympy

p = [2]

i = 3
while sum(p) < 10**3:
    for j in p:
        if i % j == 0:
            break
    else: 
        p.append(i)
    i += 2
p.pop(-1)

numPrimes = len(p)

def maximalPrime():
    for i in range(numPrimes, 1, -1):
        for j in range(numPrimes - i, 0, -1):
            primeSum = sum(p[j:i+j])
            if sympy.isprime(primeSum):
                return primeSum
            
print(maximalPrime())