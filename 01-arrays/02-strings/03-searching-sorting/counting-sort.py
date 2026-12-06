n = int(input())
arr = list(map(int, input().split()))

max_num = max(arr)

count = [0] * (max_num + 1)

for num in arr:
    count[num] += 1

for i in range(len(count)):
    for j in range(count[i]):
        print(i, end=" ")
