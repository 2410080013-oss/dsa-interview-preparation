n = int(input())

words = []

for i in range(n):
    words.append(input())

prefix = words[0]

for word in words:
    while not word.startswith(prefix):
        prefix = prefix[:-1]

        if prefix == "":
            break

print(prefix)
