
def generate_permutations(arr, current):
    if len(arr) == 0:
        print(current)
        return

    for i in range(len(arr)):
        remaining = arr[:i] + arr[i + 1:]
        generate_permutations(remaining, current + [arr[i]])


n = int(input())
arr = list(map(int, input().split()))

generate_permutations(arr, [])
