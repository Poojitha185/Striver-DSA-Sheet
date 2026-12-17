#Time Complexity: O(1), because each push, pop, peek, isEmpty, and size operation only accesses the top pointer and the counter.
#Space Complexity: O(N), because N stored stack values need N linked list nodes. Each individual operation uses O(1) extra space.

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self):
        self.top = None
        self.size = 0

    def push(self, x):
        new_node = Node(x)
        new_node.next = self.top
        self.top = new_node
        self.size += 1

    def pop(self):
        if self.top is None:
            return -1
        temp = self.top
        self.top = self.top.next
        self.size -= 1
        return temp.value

    def top_node(self):
        if self.top is None:
            return -1
        return self.top.value

    def size_count(self):
        return self.size

    def isEmpty(self):
        return self.top is None

    def display(self):
        temp = self.top
        while temp:
            print(temp.value, end=" ")
            temp = temp.next
        print()


ll = LinkedList()
operations = input("Enter operations: ").split(",")

for op in operations:
    op = op.strip().strip('"').strip("'")

    if op.startswith("push"):
        x = int(op[5:-1])
        ll.push(x)
    elif op == "pop":
        print(ll.pop())
    elif op == "top":
        print(ll.top_node())
    elif op == "isEmpty":
        print(ll.isEmpty())
    elif op == "display":
        ll.display()