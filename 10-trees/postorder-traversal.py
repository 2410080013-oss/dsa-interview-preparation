
class Node:
    def __init__(self, value):
        self.data = value
        self.left = None
        self.right = None


def postorder(root):
    if root is None:
        return

    postorder(root.left)
    postorder(root.right)
    print(root.data, end=" ")


root = Node(10)
root.left = Node(20)
root.right = Node(30)
root.left.left = Node(40)
root.left.right = Node(50)

print("Postorder Traversal:")
postorder(root)
