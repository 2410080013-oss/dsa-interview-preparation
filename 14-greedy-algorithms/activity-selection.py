
n = int(input("Enter number of activities: "))

activities = []

for i in range(n):
    start, end = map(int, input().split())
    activities.append((start, end))

activities.sort(key=lambda x: x[1])

selected = []
last_end = -1

for start, end in activities:
    if start >= last_end:
        selected.append((start, end))
        last_end = end

print("Selected Activities:")

for activity in selected:
    print(activity)

print("Maximum Activities:", len(selected))
