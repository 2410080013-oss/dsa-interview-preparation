
import heapq
from collections import Counter

n = int(input())
arr = list(map(int, input().split()))
k = int(input())

frequency = Counter(arr)

heap = []

for num, count in frequency.items():
    heapq.heappush(heap, (-count, num))

result = []

for i in range(min(k, len(heap))):
    count, num = heapq.heappop(heap)
    result.append(num)

print("Top K Frequent Elements:", result)
