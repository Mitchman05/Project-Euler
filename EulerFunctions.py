import math

def primeFinder(n):
    p = [2]
    for i in range(3, int(n) + 1, 2):
        for j in p:
            if i % j == 0:
                break
        else: 
            p.append(i)
    return p

def primeFactors(n):
    p = primeFinder(math.sqrt(n))
    factors = [prime for prime in p if not n % prime]
    return factors

def totientFunction(n):
    totient = n
    for p in primeFactors(n):
        totient *= 1 - 1/p
    return totient
    
def factorsOf(n):
    factors = [1, n]
    for i in range(2, int(math.sqrt(n))):
        if not n % i:
            factors.append(i)
            factors.append(n//i)
    return factors