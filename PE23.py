from EulerFunctions import factorsOf

abundants = []

for i in range(1, 28123):
    if i <= sum(factorsOf(i)):
        abundants.append(i)

notAbundantSumSum = sum(i for i in range(28123))

for i in range(1, 28123):
    abundantSum = False
    for j in abundants:
        if i - j in abundants:
            abundantSum = True
    if abundantSum:
        notAbundantSumSum -= i

print(notAbundantSumSum)