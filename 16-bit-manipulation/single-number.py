
n = int(input("Enter number of elements: "))

arr = list(map(int, input().split()))

result = 0

for num in arr:
    result = result ^ num

print("Non-Repeating Number:", result)
