
n = int(input("Enter number of children: "))
greed = list(map(int, input().split()))

m = int(input("Enter number of cookies: "))
cookies = list(map(int, input().split()))

greed.sort()
cookies.sort()

i = 0
j = 0
happy = 0

while i < n and j < m:

    if cookies[j] >= greed[i]:
        happy += 1
        i += 1

    j += 1

print("Maximum Happy Children:", happy)
