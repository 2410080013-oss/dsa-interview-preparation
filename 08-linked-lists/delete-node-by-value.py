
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

if head is not None:
    if head.data == value:
        head = head.next
    else:
        current = head

        while current.next is not None:
            if current.next.data == value:
                current.next = current.next.next
                break

            current = current.next

current = head

while current is not None:
    print(current.data, end=" ")
    current = current.next
