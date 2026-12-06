
import heapq

class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq


def generate_codes(root, code, codes):

    if root is None:
        return

    if root.char is not None:
        codes[root.char] = code if code else "0"
        return

    generate_codes(root.left, code + "0", codes)
    generate_codes(root.right, code + "1", codes)


n = int(input("Enter number of characters: "))

heap = []

for i in range(n):
    char, freq = input().split()
    heapq.heappush(heap, Node(char, int(freq)))

while len(heap) > 1:

    left = heapq.heappop(heap)
    right = heapq.heappop(heap)

    new_node = Node(None, left.freq + right.freq)
    new_node.left = left
    new_node.right = right

    heapq.heappush(heap, new_node)

root = heap[0]

codes = {}
generate_codes(root, "", codes)

print("Huffman Codes:")

for char, code in sorted(codes.items()):
    print(char, ":", code)
