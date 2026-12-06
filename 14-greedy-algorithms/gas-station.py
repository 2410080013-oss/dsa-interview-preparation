
n = int(input("Enter number of gas stations: "))

gas = list(map(int, input().split()))
cost = list(map(int, input().split()))

total_gas = 0
current_gas = 0
start = 0

for i in range(n):

    total_gas += gas[i] - cost[i]
    current_gas += gas[i] - cost[i]

    if current_gas < 0:
        start = i + 1
        current_gas = 0

if total_gas >= 0:
    print("Starting Station:", start)
else:
    print("Starting Station: -1")
