
maxnum = 1

# Bruh how do I do this?
for i in range(100,999):
    for j in range(100,999):
        prod = i*j
        if (prod != int(str(prod)[::-1])):
            continue
        if (prod < maxnum):
            continue
        maxnum = prod

print(maxnum)
