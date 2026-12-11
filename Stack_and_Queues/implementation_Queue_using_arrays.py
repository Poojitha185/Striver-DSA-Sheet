# TC: push(), pop(), top(), size(), isEmpty() -> O(1)
# display() -> O(N)
# SC: O(N) - Array of size N is used to implement the queue.

class Queue:

    def __init__(self,size):
        self.start=-1
        self.end=-1
        self.crnt_size=0
        self.q=[-1]*size

    def push(q,x):
        if q.crnt_size==len(q.q):
            print("queue is full")
            return

        if q.crnt_size==0:
            q.start=0
            q.end=0
        else:
            q.end+=1

        q.q[q.end]=x
        q.crnt_size+=1

    def pop(q):
        if q.crnt_size==0:
            print("no elements, queue is empty")
            return

        cr_elmnt=q.q[q.start]

        if q.crnt_size==1:
            q.start=-1
            q.end=-1
        else:
            q.start+=1

        q.crnt_size-=1
        return cr_elmnt

    def top(q):
        if q.crnt_size==0:
            print("queue is empty")
            return
        else:
            return q.q[q.start]

    def size(q):
        return q.crnt_size

    def display(q):
        for i in range(q.start,q.end+1):
            print(q.q[i],end=" ")
        print()

    def isEmpty(q):
        return q.crnt_size==0


operations = input("Enter operations: ").split(",")
size = int(input("Enter queue size: "))
q = Queue(size)

for op in operations:
    op=op.strip()

    if op.startswith("push"):
        x = int(op[5:-1])
        q.push(x)

    elif op == "pop()":
        print(q.pop())

    elif op == "top()":
        print(q.top())

    elif op == "size()":
        print(q.size())

    elif op == "display()":
        q.display()

    elif op == "empty()":
        print(q.isEmpty())
