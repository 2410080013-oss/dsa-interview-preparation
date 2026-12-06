n = int(input())
arr = list(map(int, input().split()))
target = int(input())

seen = set()
pairs = set()

for num in arr:
    required = target - num

    if required in seen:
        pair = tuple(sorted((num, required)))
        pairs.add(pair)

    seen.add(num)

if pairs:
    for a, b in sorted(pairs):
        print(a, b)
else:
    print("No Pairs Found")
