
import heapq

arr = list(map(int, input().split()))

print("Original Array:", arr)

heapq.heapify(arr)

print("After Heapify:", arr)
print("Smallest Element:", arr[0])
