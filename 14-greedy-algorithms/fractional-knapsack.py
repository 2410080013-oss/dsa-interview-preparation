
n = int(input("Enter number of items: "))

items = []

for i in range(n):
    weight, value = map(int, input().split())
    ratio = value / weight
    items.append((ratio, weight, value))

capacity = int(input("Enter knapsack capacity: "))

items.sort(reverse=True)

total_value = 0

for ratio, weight, value in items:

    if capacity >= weight:
        total_value += value
        capacity -= weight

    else:
        total_value += ratio * capacity
        capacity = 0
        break

print("Maximum Value:", total_value)
