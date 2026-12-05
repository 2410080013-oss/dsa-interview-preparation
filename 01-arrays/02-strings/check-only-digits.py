s = input()

is_digit = True

if len(s) == 0:
    is_digit = False

for char in s:
    if char < '0' or char > '9':
        is_digit = False
        break

if is_digit:
    print("Yes")
else:
    print("No")
