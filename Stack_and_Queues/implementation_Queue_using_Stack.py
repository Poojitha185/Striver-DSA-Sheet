class Queue:
    def __init__(self):
        self.stack1=[]
        self.stack2=[]
    def push(self, x):
        while len(self.stack1) != 0:
            self.stack2.append(self.stack1.pop())

        self.stack1.append(x)

        while len(self.stack2) != 0:
            self.stack1.append(self.stack2.pop())
    def pop(self):
        if len(self.stack1) == 0:
            print("Queue is empty")
            return None
        return self.stack1.pop()
    def top(self):
        if len(self.stack1) == 0:
            print("Queue is empty")
            return None
        return self.stack1[-1]
    def size(self):
        return len(self.stack1)
    def isEmpty(self):
        return len(self.stack1) == 0
    
operations = input("Enter operations: ").split(",")
q=Queue()
for op in operations:
    op=op.strip()
    if op.startswith("push"):
        x=int(input("Enter element to push: "))
        q.push(x)
    elif op=="pop":
        print(q.pop())
    elif op=="top":
        print(q.top())
    elif op=="size":
        print(q.size())
    elif op=="isEmpty":
        print(q.isEmpty())