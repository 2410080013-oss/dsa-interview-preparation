n = int(input())
height = list(map(int, input().split()))

left = 0
right = n - 1

max_water = 0

while left < right:
    width = right - left

    h = min(height[left], height[right])

    area = width * h

    max_water = max(max_water, area)

    if height[left] < height[right]:
        left += 1
    else:
        right -= 1

print(max_water)
