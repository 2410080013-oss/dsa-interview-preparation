
n = int(input("Enter number of elements: "))

arr = list(map(int, input().split()))

result = 0

for bit in range(32):

    count = 0

    for num in arr:
        if (num >> bit) & 1:
            count += 1

    if count % 3 != 0:
        result = result | (1 << bit)

# Convert to signed 32-bit integer
if result >= (1 << 31):
    result -= (1 << 32)

print("Single Number:", result)
