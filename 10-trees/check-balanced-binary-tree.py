
class Node:
    def __init__(self, value):
        self.data = value
        self.left = None
        self.right = None


def check_height(root):
    if root is None:
        return 0

    left_height = check_height(root.left)

    if left_height == -1:
        return -1

    right_height = check_height(root.right)

    if right_height == -1:
        return -1

    if abs(left_height - right_height) > 1:
        return -1

    return 1 + max(left_height, right_height)


def is_balanced(root):
    return check_height(root) != -1


root = Node(10)
root.left = Node(20)
root.right = Node(30)
root.left.left = Node(40)
root.left.right = Node(50)

if is_balanced(root):
    print("Balanced Binary Tree")
else:
    print("Not a Balanced Binary Tree")
