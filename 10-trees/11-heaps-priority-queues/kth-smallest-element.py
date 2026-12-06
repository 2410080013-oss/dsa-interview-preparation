
import heapq

n = int(input())
arr = list(map(int, input().split()))
k = int(input())

heap = []

for num in arr:
    heapq.heappush(heap, -num)

    if len(heap) > k:
        heapq.heappop(heap)

print("Kth Smallest Element:", -heap[0])
