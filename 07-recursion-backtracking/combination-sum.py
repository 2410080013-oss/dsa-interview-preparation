
def combination_sum(arr, target, index, current):
    if target == 0:
        print(current)
        return

    if target < 0 or index == len(arr):
        return


    current.append(arr[index])
    combination_sum(arr, target - arr[index], index, current)


    current.pop()

   
    combination_sum(arr, target, index + 1, current)


n = int(input())
arr = list(map(int, input().split()))
target = int(input())

combination_sum(arr, target, 0, [])
