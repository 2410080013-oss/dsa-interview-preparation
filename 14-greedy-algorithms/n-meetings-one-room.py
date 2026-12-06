
n = int(input("Enter number of meetings: "))

meetings = []

for i in range(n):
    start, end = map(int, input().split())
    meetings.append((start, end, i + 1))

meetings.sort(key=lambda x: x[1])

selected = []
last_end = -1

for start, end, meeting_id in meetings:
    if start >= last_end:
        selected.append(meeting_id)
        last_end = end

print("Selected Meeting Numbers:", selected)
print("Maximum Meetings:", len(selected))
