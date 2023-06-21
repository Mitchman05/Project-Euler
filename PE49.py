Answers = []
primes = [2]

def permutationOf(a, b):
    a = [num for num in str(a)]
    b = [num for num in str(b)]
    for num in a:
        if num not in b:
            return False
        b.pop(b.index(num))
    return True

for i in range(3, 10**4, 2):
    for j in primes:
        if i % j == 0:
            break
    else: 
        primes.append(i)

for i in range(2, 5000, 2):
    for prime in primes:
        if prime < 1000: 
            continue
        prime2 = prime + i
        prime3 = prime + 2*i
        if prime2 not in primes or prime3 not in primes:
            continue
        if not permutationOf(prime, prime2) or not permutationOf(prime, prime3):
            continue
        Answers.append([prime, prime2, prime3])

print(Answers)