import math

n = 600851475143
p = []

for i in range(2, math.isqrt(n)):
    for j in p:
        if i % j == 0:
            break
    else: 
        if n % i == 0:
            p.append(i)
print(p[-1])

