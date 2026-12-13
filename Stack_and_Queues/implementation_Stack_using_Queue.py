
import queue

class stack:
    def __init__(self):
        self.q = queue.Queue()

    # TC: O(N)
    # SC: O(1) auxiliary
    def push(self, x):
        s = self.q.qsize()
        self.q.put(x)
        for i in range(1, s+1):
            self.q.put(self.q.get())

    # TC: O(1)
    # SC: O(1)
    def pop(self):
        if self.q.empty():
            print("stack is empty")
            return
        return self.q.get()

    # TC: O(1)
    # SC: O(1)
    def top(self):
        if self.q.empty():
            print("stack is empty")
            return
        return self.q.queue[0]

    # TC: O(1)
    # SC: O(1)
    def size(self):
        return self.q.qsize()

    # TC: O(1)
    # SC: O(1)
    def isEmpty(self):
        return self.q.empty()

operations = input("Enter operations: ").split(",")
s = stack()
for op in operations:
    op = op.strip()
    if op == "push":
        x = int(input("Enter element to push: "))
        s.push(x)
    elif op == "pop":
        print(s.pop())
    elif op == "top":
        print(s.top())
    elif op == "size":
        print(s.size())
    elif op == "isEmpty":
        print(s.isEmpty())


