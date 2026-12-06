
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


n = int(input())
arr = list(map(int, input().split()))
value = int(input())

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

new_node = Node(value)

if head is None:
    head = new_node
else:
    current = head

    while current.next is not None:
        current = current.next

    current.next = new_node

current = head

while current is not None:
    print(current.data, end=" ")
    current = current.next
