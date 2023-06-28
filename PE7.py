def nthPrime(n):
    p = [2]
    i = 3
    while len(p) < n:
        for prime in p:
            if not i%prime:
                break
        else: p.append(i)
        i += 2
    return p[-1]
num = int(input("What number do you want?\n"))
print(nthPrime(num))