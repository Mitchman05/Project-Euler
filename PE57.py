
total = 0
a = 3
b = 2
expansions = []

for i in range(1000):
    expansions.append([a, b])
    b = a + b
    a = 2*b - a

for [x,y] in expansions:
    if len(str(x)) > len(str(y)):
        total += 1

print(total)