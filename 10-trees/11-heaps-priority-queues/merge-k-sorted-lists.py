
import heapq

k = int(input())

lists = []

for i in range(k):
    arr = list(map(int, input().split()))
    lists.append(arr)

heap = []

for i in range(k):
    if lists[i]:
        heapq.heappush(heap, (lists[i][0], i, 0))

result = []

while heap:
    value, list_index, element_index = heapq.heappop(heap)

    result.append(value)

    next_index = element_index + 1

    if next_index < len(lists[list_index]):
        next_value = lists[list_index][next_index]

        heapq.heappush(
            heap,
            (next_value, list_index, next_index)
        )

print("Merged List:", result)
