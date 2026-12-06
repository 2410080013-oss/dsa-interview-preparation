
n = int(input("Enter number of jobs: "))

jobs = []

for i in range(n):
    job_id, deadline, profit = input().split()
    jobs.append((job_id, int(deadline), int(profit)))

jobs.sort(key=lambda x: x[2], reverse=True)

max_deadline = max(job[1] for job in jobs)
slots = [None] * (max_deadline + 1)

total_profit = 0

for job_id, deadline, profit in jobs:
    for slot in range(min(deadline, max_deadline), 0, -1):
        if slots[slot] is None:
            slots[slot] = job_id
            total_profit += profit
            break

print("Selected Jobs:", [job for job in slots[1:] if job])
print("Maximum Profit:", total_profit)
