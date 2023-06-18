maxNum = 10 ** 999
i = 1
F = [1,1]

while F[-1] < maxNum:
    F.append(F[-1] + F[-2])

print(len(F))
