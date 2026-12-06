
import heapq

heap = []

n = int(input())

for i in range(n):
    value = int(input())
    heapq.heappush(heap, value)

print("Before Insertion:", heap)

new_value = int(input())

heapq.heappush(heap, new_value)

print("After Insertion:", heap)
print("Smallest Element:", heap[0])
