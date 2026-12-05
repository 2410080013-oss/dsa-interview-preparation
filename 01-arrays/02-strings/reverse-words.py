s = input()

words = s.split()

left = 0
right = len(words) - 1

while left < right:
    temp = words[left]
    words[left] = words[right]
    words[right] = temp

    left = left + 1
    right = right - 1

print(" ".join(words))
