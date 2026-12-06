
num = int(input("Enter a number: "))
bits = int(input("Enter number of bits: "))

result = 0

for i in range(bits):
    result = result << 1
    result = result | (num & 1)
    num = num >> 1

print("Reversed Bits:", result)
