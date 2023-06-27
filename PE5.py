import math
import EulerFunctions

num = int(input("What number do you want to test?\n"))

primes = EulerFunctions.primeFinder(num)
lcm = 1

for prime in primes:
    lcm *= prime ** int(math.log(num, prime))

print(f"The LCM of all integers up to {num} is {lcm} :D")