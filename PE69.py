import EulerFunctions
import math

upperBound = 10**int(input("What power of 10 do you want to find the max up to?\n"))

p = EulerFunctions.primeFinder(math.sqrt(upperBound))

totientList = [1,1]
for i in range(2, upperBound):
    reciprocalTotient = 1
    for prime in p:
        if not i % prime:
            reciprocalTotient *= prime/(prime-1)
    totientList.append(reciprocalTotient)

maxTotient = max(totientList)
print(maxTotient)
print(totientList.index(maxTotient))