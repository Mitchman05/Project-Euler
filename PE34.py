import math

def digitFactorial(num):
    return sum(math.factorial(int(digit)) for digit in str(num))

total = -3
for i in range(7 * math.factorial(9)):
    if i == digitFactorial(i):
        print(i)
        total += i

print(total)