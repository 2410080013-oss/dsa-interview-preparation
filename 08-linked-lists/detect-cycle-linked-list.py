
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


n = int(input())
arr = list(map(int, input().split()))
position = int(input())

head = None
current = None
nodes = []

for num in arr:
    new_node = Node(num)
    nodes.append(new_node)

    if head is None:
        head = new_node
        current = new_node
    else:
        current.next = new_node
        current = new_node

# Create a cycle if position is valid
if 0 <= position < n:
    current.next = nodes[position]

slow = head
fast = head
has_cycle = False

while fast is not None and fast.next is not None:
    slow = slow.next
    fast = fast.next.next

    if slow == fast:
        has_cycle = True
        break

if has_cycle:
    print("Cycle Detected")
else:
    print("No Cycle")
