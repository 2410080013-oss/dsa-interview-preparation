
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


n = int(input())
arr = list(map(int, input().split()))
target = int(input())

head = None
current = None

for num in arr:
    new_node = Node(num)

    if head is None:
        head = new_node
        current = new_node
    else:
        current.next = new_node
        current = new_node

position = 1
current = head
found = False

while current is not None:
    if current.data == target:
        print("Element Found at Position", position)
        found = True
        break

    current = current.next
    position += 1

if not found:
    print("Element Not Found")
