
class Node:
    def __init__(self, value):
        self.data = value
        self.left = None
        self.right = None


root = Node(10)

root.left = Node(20)
root.right = Node(30)

root.left.left = Node(40)
root.left.right = Node(50)

print("Root:", root.data)
print("Left Child:", root.left.data)
print("Right Child:", root.right.data)
print("Left Child of 20:", root.left.left.data)
print("Right Child of 20:", root.left.right.data)
