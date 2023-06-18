sequence = []

for a in range(2,101):
    for b in range(2, 101):
        num = a ** b
        if num in sequence:
            continue
        sequence.append(num)

print(len(sequence))
