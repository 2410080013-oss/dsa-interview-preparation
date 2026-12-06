
import heapq

heap = []

n = int(input())

for i in range(n):
    value = int(input())
    heapq.heappush(heap, -value)

print("Max Heap:", [-x for x in heap])

print("Largest Element:", -heap[0])

removed = -heapq.heappop(heap)

print("Removed Element:", removed)
print("After Deletion:", [-x for x in heap])
