class Node:
    def __init__(self, value: int):
        self.value = value
        self.next = None


class LinkedQueue:
    def __init__(self):
        # Both references start empty.
        self.front = None
        self.rear = None

    def enqueue(self, value: int) -> None:
        node = Node(value)

        # The first node becomes both the front and the rear.
        if self.isEmpty():
            self.front = node
        else:
            # Attach the new node after the current rear.
            self.rear.next = node

        self.rear = node

    def dequeue(self) -> int:
        if self.isEmpty():
            return -1

        # Save the front value before advancing to the next node.
        value = self.front.value
        self.front = self.front.next

        # Clear the rear when the final node has been removed.
        if self.front is None:
            self.rear = None

        return value

    def peek(self) -> int:
        return -1 if self.isEmpty() else self.front.value

    def isEmpty(self) -> bool:
        return self.front is None


def main() -> None:
    # Run the operations from the first example.
    queue = LinkedQueue()
    queue.enqueue(10)
    queue.enqueue(20)

    # Print the values returned by the remaining operations.
    print(queue.peek())
    print(queue.dequeue())
    print(queue.dequeue())
    print(str(queue.isEmpty()).lower())


if __name__ == "__main__":
    main()