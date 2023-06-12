num = 28433

for i in range(7830457):
    num = int(str(num * 2)[-10:])

num += 1
print(num)