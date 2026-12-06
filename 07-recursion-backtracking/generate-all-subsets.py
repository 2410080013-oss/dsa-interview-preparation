
def generate_subsets(arr, index, current):
    if index == len(arr):
        print(current)
        return


    current.append(arr[index])
    generate_subsets(arr, index + 1, current)

    current.pop()


    generate_subsets(arr, index + 1, current)


n = int(input())
arr = list(map(int, input().split()))

generate_subsets(arr, 0, [])
