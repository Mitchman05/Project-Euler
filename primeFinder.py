primes = [2]

for i in range(3, 10**3, 2):
    for j in primes:
        if i % j == 0:
            break
    else: 
        primes.append(i)