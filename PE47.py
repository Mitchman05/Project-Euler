import math

primes = [2]
found = False

def numPrimeFactors(n):
    total = 0
    for p in primes:
        if p > n:
            continue
        if not n % p:
            total += 1
    return total

for i in range(3, 10**3, 2):
    for j in primes:
        if i % j == 0:
            break
    else: 
        primes.append(i)

i = 2
factorTotals = [0,0,1]
while not found:
    i += 1
    factorTotals.append(numPrimeFactors(i))
    if factorTotals[i] == 4 & factorTotals[i] == factorTotals[i-1] & factorTotals[i] == factorTotals[i-2] & factorTotals[i] == factorTotals[i-3]:
        found = True

print(i - 3)