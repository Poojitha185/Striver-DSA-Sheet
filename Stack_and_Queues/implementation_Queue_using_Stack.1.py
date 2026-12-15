#Time Complexity: O(N) for push(), because all existing values move to helperStack and then back to mainStack. pop(), peek(), and empty() take O(1) time because the queue front always remains at the top of mainStack.
#Space Complexity: O(N), mainStack and helperStack can each require space for up to N values. Counting both stack capacities gives O(N) + O(N) = O(2*N). Removing the constant factor simplifies the total to O(N).

#Moving all values during every push() is unnecessary. New values stay in inputStack until peek() or pop() needs the queue front.This method uses lazy transfer, meaning values move from inputStack to outputStack only when outputStack becomes empty.
#The transfer reverses the order and places the oldest value on top. Each value moves only once, so the average time per operation is O(1).
#this approach is useful and less expensive when push() is called more often than pop() and peek().Bcz push() takes O(1) time, while pop() and peek() take O(N) time in worst case but O(1) time in average case.

class Queue:
    def __init__(self):
        self.stack1=[]
        self.stack2=[]
    def push(self, x):
        self.stack1.append(x)
    def pop(self):
        if len(self.stack2)!=0:
            return (self.stack2.pop())
        else:
            while len(self.stack1) != 0:                   #instaed of stack2 = stack1 → Both refer to the same list.we use while + pop() + append() → Transfers and reverses elements this is what needed
              self.stack2.append(self.stack1.pop())
            return (self.stack2.pop())
    def top(self):
        if len(self.stack2)!=0:
            return (self.stack2[-1])
        else:
            while len(self.stack1) != 0:
               self.stack2.append(self.stack1.pop())
            return (self.stack2[-1])
    def size(self):
        return len(self.stack1) + len(self.stack2)
    
    def isEmpty(self):
        return len(self.stack1) == 0 and len(self.stack2) == 0
    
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