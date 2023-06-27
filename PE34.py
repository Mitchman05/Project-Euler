import math

def digitFactorial(num):
    return sum(math.factorial(int(digit)) for digit in str(num))

total = 0
for i in range(3, 7 * math.factorial(9)):
    if i == digitFactorial(i):
        total += i

print(total)