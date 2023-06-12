hundredCount = 900
hundredLetters = 7
oneCount = 201
oneLetters = 3
singleDigitCount = 200
singleDigitLetters = 3 + 5 + 4 + 3 + 5 + 5 + 4
teensCount = 100
teensLetters = 3 + 6 + 6 + 8 + 8 + 7 + 7 + 9 + 8 + 8
tensDigitCount = 100
tensDigitLetters = 6 + 6 + 6 + 5 + 7 + 7 + 6
andCount = hundredCount - 9

totalLetters = oneCount*3 + hundredCount*7 + singleDigitCount*singleDigitLetters + tensDigitCount*tensDigitLetters + andCount*3 + 100*teensLetters

print(totalLetters)