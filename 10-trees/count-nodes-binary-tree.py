
class Node:
    def __init__(self, value):
        self.data = value
        self.left = None
        self.right = None


def count_nodes(root):
    if root is None:
        return 0

    left_count = count_nodes(root.left)
    right_count = count_nodes(root.right)

    return 1 + left_count + right_count


root = Node(10)
root.left = Node(20)
root.right = Node(30)
root.left.left = Node(40)
root.left.right = Node(50)

print("Total Nodes:", count_nodes(root))
