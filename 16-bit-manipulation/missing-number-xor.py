
n = int(input("Enter the value of n: "))

arr = list(map(int, input().split()))

result = 0

for i in range(n + 1):
    result = result ^ i

for num in arr:
    result = result ^ num

print("Missing Number:", result)
