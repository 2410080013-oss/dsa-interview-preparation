
n = int(input("Enter number of elements: "))
arr = list(map(int, input().split()))

max_reach = 0
can_reach = True

for i in range(n):

    if i > max_reach:
        can_reach = False
        break

    max_reach = max(max_reach, i + arr[i])

    if max_reach >= n - 1:
        break

if can_reach and max_reach >= n - 1:
    print("Can Reach the End")
else:
    print("Cannot Reach the End")
