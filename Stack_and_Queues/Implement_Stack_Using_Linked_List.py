class Node:
    # Creates one linked list node.
    def __init__(self, value: int) -> None:
        self.data = value
        self.next = None


class Solution:
    # Initializes an empty linked list stack.
    def __init__(self) -> None:
        self.top_node = None
        self.count = 0

    # Inserts a value at stack top.
    def push(self, value: int) -> None:
        new_node = Node(value)

        # New node points to the old top.
        # Existing values stay below the new value.
        new_node.next = self.top_node

        # Top moves to the newest node.
        self.top_node = new_node

        # Count grows after one inserted value.
        self.count += 1

    # Removes and returns the top value.
    def pop(self) -> int:
        # Empty stack access causes underflow.
        if self.top_node is None:
            return -1

        removed_node = self.top_node
        removed_value = removed_node.data

        # Next node becomes top after removal.
        self.top_node = self.top_node.next

        # Count shrinks after one removed value.
        self.count -= 1

        return removed_value

    # Returns the top value without removal.
    def peek(self) -> int:
        # Empty stack access has no top value.
        if self.top_node is None:
            return -1

        return self.top_node.data

    # Checks whether the stack has no nodes.
    def isEmpty(self) -> bool:
        return self.top_node is None

    # Returns the number of stored values.
    def size(self) -> int:
        return self.count


# Driver code
def main() -> None:
    obj = Solution()
    obj.push(10)
    obj.push(20)
    obj.push(30)

    print(obj.peek())
    print(obj.pop())
    print(obj.peek())
    print(obj.size())
    print(str(obj.isEmpty()).lower())


if __name__ == "__main__":
    main()