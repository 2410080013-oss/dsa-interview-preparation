s = input()

frequency = {}

for char in s:
    if char in frequency:
        frequency[char] = frequency[char] + 1
    else:
        frequency[char] = 1

found = False

for char in s:
    if frequency[char] == 1:
        print(char)
        found = True
        break

if not found:
    print(-1)
