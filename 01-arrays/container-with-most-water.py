n = int(input())
height = list(map(int, input().split()))

left = 0
right = n - 1
maximum = 0

while left < right:
    width = right - left
    h = min(height[left], height[right])

    area = width * h

    if area > maximum:
        maximum = area

    if height[left] < height[right]:
        left = left + 1
    else:
        right = right - 1

print(maximum)
