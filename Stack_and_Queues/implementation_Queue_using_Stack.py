#Time Complexity: O(2N) for push(), because all existing values move to helperStack and then back to mainStack. pop(), peek(), and empty() take O(1) time because the queue front always remains at the top of mainStack.
#Space Complexity: O(N), mainStack and helperStack can each require space for up to N values. Counting both stack capacities gives O(N) + O(N) = O(2*N). Removing the constant factor simplifies the total to O(N).

#A queue removes the oldest value first, while a stack removes the newest value first. Keeping the queue front at the top of mainStack solves the difference.
#During push(), all existing values move to helperStack. The new value enters mainStack, and all older values move back. The oldest value then remains at the top.
#This approach makes pop() and peek() easy, but push() takes O(N) time.
#This is useful and less expensive when pop() and peek() are called more often than push().Bcz pop() and peek() take O(1) time, while push() takes O(N) time.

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