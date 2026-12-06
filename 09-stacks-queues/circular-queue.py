
size = int(input())

queue = [0] * size
front = -1
rear = -1

def enqueue(value):
    global front, rear

    if (rear + 1) % size == front:
        print("Queue is Full")
        return

    if front == -1:
        front = 0

    rear = (rear + 1) % size
    queue[rear] = value

def dequeue():
    global front, rear

    if front == -1:
        print("Queue is Empty")
        return

    print("Removed:", queue[front])

    if front == rear:
        front = -1
        rear = -1
    else:
        front = (front + 1) % size

def display():
    if front == -1:
        print("Queue is Empty")
        return

    i = front
    while True:
        print(queue[i], end=" ")
        if i == rear:
            break
        i = (i + 1) % size
    print()

enqueue(10)
enqueue(20)
enqueue(30)

print("Queue:")
display()

dequeue()

print("After Dequeue:")
display()

enqueue(40)

print("After Enqueue:")
display()
