file = open("0022_names.txt", 'r')
text = file.read()
file.close

NAMES = text.strip("\"\"").split("\",\"")

alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

