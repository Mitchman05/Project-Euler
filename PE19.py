import math

bigNum = str(math.factorial(100))
digits = []

for i in range(len(bigNum)):
    digits.append(int(bigNum[i]))

print(sum(digits))