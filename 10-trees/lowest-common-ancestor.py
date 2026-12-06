
class Node:
    def __init__(self, value):
        self.data = value
        self.left = None
        self.right = None


def lowest_common_ancestor(root, p, q):
    if root is None:
        return None

    if root.data == p or root.data == q:
        return root

    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)

    if left and right:
        return root

    if left:
        return left

    return right


root = Node(10)
root.left = Node(20)
root.right = Node(30)
root.left.left = Node(40)
root.left.right = Node(50)

p = int(input())
q = int(input())

answer = lowest_common_ancestor(root, p, q)

if answer:
    print("Lowest Common Ancestor:", answer.data)
else:
    print("Ancestor Not Found")
