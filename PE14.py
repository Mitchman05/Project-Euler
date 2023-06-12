collatzSequences = []

for i in range(1, 10**6):
    currentSequence = [i]
    while i != 1:
        if i % 2 == 0:
            i = i // 2
        else:
            i = 3*i + 1
        currentSequence.append(i)
    collatzSequences.append(currentSequence)

sequenceLengths = [len(seq) for seq in collatzSequences]
maxIndex = sequenceLengths.index(max(sequenceLengths))
print(maxIndex + 1)
