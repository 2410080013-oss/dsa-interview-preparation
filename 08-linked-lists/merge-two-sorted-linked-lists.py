
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def create_linked_list(arr):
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

    return head


def merge_lists(list1, list2):
    dummy = Node(0)
    current = dummy

    while list1 is not None and list2 is not None:
        if list1.data <= list2.data:
            current.next = list1
            list1 = list1.next
        else:
            current.next = list2
            list2 = list2.next

        current = current.next

    if list1 is not None:
        current.next = list1
    else:
        current.next = list2

    return dummy.next


n = int(input())
arr1 = list(map(int, input().split()))

m = int(input())
arr2 = list(map(int, input().split()))

list1 = create_linked_list(arr1)
list2 = create_linked_list(arr2)

merged = merge_lists(list1, list2)

while merged is not None:
    print(merged.data, end=" ")
    merged = merged.next
