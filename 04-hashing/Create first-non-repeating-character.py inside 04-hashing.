s = input()

frequency = {}

for ch in s:
    if ch in frequency:
        frequency[ch] += 1
    else:
        frequency[ch] = 1

found = False

for ch in s:
    if frequency[ch] == 1:
        print(ch)
        found = True
        break

if not found:
    print("No Unique Character")
