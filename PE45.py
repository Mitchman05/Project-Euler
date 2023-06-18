import math

i  = 1
F = []
P = []
H = []
"""
while True:
    F.append(i * (i+1) / 2)
    P.append(i * (3*i-1) / 2)
    H.append(i * (2*i -1))
    i += 1
    if F[-1] not in P or F[-1] not in H:
        continue
    if F[-1] == 1 or F[-1] == 40755:
        continue
    break
print(F[-1])
"""

while True:
    i = i+1
    h = i * (2*i - 1)
    pTest = (1 + math.sqrt(1 + 24*h))/6
    if int(pTest) == pTest and h != 40755:
        break
print(h)
