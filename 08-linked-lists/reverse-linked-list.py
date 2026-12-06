
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


n = int(input())
arr = list(map(int, input().split()))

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

previous = None
current = head

while current is not None:
    next_node = current.next

    current.next = previous

    previous = current
    current = next_node

head = previous

current = head

while current is not None:
    print(current.data, end=" ")
    current = current.next
