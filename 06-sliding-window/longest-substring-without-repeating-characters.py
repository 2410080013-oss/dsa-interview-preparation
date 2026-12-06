
s = input()

left = 0
max_length = 0
seen = {}

for right in range(len(s)):
    char = s[right]

    if char in seen and seen[char] >= left:
        left = seen[char] + 1

    seen[char] = right

    current_length = right - left + 1

    if current_length > max_length:
        max_length = current_length

print(max_length)
