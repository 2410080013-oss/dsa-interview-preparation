
import heapq

heap = []

n = int(input())

for i in range(n):
    value = int(input())
    heapq.heappush(heap, value)

print("Min Heap:", heap)

print("Smallest Element:", heap[0])

removed = heapq.heappop(heap)

print("Removed Element:", removed)
print("After Deletion:", heap)
