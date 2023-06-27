from EulerFunctions import divisorsOf

abundants = []

for i in range(1, 28123):
    if i < sum(divisorsOf(i)):
        abundants.append(i)

sums = [0] * 28123
for i in range(len(abundants)):
    for j in range(i, len(abundants)):
        sumOfAbundants = abundants[i] + abundants[j]
        if sumOfAbundants < 28123:
            if not sums[sumOfAbundants]:
                sums[sumOfAbundants] = sumOfAbundants

total = 0
for i in range(len(sums)):
    if not sums[i]:
        total += i
print(total)