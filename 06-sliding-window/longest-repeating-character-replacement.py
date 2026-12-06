
s = input()
k = int(input())

left = 0
max_frequency = 0
max_length = 0
frequency = {}

for right in range(len(s)):
    char = s[right]

    frequency[char] = frequency.get(char, 0) + 1

    if frequency[char] > max_frequency:
        max_frequency = frequency[char]

    window_length = right - left + 1

    while window_length - max_frequency > k:
        left_char = s[left]
        frequency[left_char] -= 1
        left += 1

        window_length = right - left + 1

    if window_length > max_length:
        max_length = window_length

print(max_length)
