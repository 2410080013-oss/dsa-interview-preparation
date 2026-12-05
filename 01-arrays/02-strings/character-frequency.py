s = input()

frequency = {}

for char in s:
    if char in frequency:
        frequency[char] = frequency[char] + 1
    else:
        frequency[char] = 1

for char in frequency:
    print(char + ":", frequency[char])
