s = input()

result = ""

for char in s:
    if char not in result:
        result = result + char

print(result)
