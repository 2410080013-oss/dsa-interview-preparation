s1 = input().lower()
s2 = input().lower()

if len(s1) != len(s2):
    print("No")
else:
    frequency = {}

    for char in s1:
        if char in frequency:
            frequency[char] = frequency[char] + 1
        else:
            frequency[char] = 1

    for char in s2:
        if char in frequency:
            frequency[char] = frequency[char] - 1
        else:
            frequency[char] = -1

    is_anagram = True

    for value in frequency.values():
        if value != 0:
            is_anagram = False
            break

    if is_anagram:
        print("Yes")
    else:
        print("No")
