
n = int(input("Enter number of trains: "))

arrival = list(map(int, input("Enter arrival times: ").split()))
departure = list(map(int, input("Enter departure times: ").split()))

arrival.sort()
departure.sort()

platforms = 0
max_platforms = 0

i = 0
j = 0

while i < n and j < n:

    if arrival[i] <= departure[j]:
        platforms += 1
        max_platforms = max(max_platforms, platforms)
        i += 1

    else:
        platforms -= 1
        j += 1

print("Minimum Platforms Required:", max_platforms)
