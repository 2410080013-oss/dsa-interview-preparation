
from collections import deque


class Node:
    def __init__(self, value):
        self.data = value
        self.left = None
        self.right = None


def level_order(root):
    if root is None:
        return

    queue = deque([root])

    while queue:
        current = queue.popleft()

        print(current.data, end=" ")

        if current.left:
            queue.append(current.left)

        if current.right:
            queue.append(current.right)


root = Node(10)
root.left = Node(20)
root.right = Node(30)
root.left.left = Node(40)
root.left.right = Node(50)

print("Level Order Traversal:")
level_order(root)
