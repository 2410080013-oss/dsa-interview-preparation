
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

slow = head
fast = head

while fast is not None and fast.next is not None:
    slow = slow.next
    fast = fast.next.next

if slow is not None:
    print(slow.data)
