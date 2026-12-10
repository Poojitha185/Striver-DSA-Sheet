# TC: push(), pop(), peek(), size(), isEmpty() -> O(1)
# display() -> O(N)
# SC: O(N) - Array of size N is used to implement the stack.fixed size stack is implemented using an array. The size of the stack is determined at the time of creation and cannot be changed dynamically. The stack operations are performed on this fixed-size array, and the space complexity remains O(N) as it depends on the size of the stack.

class Stack:
    
    def __init__(self,size):
        self.top=-1
        self.st=[-1]*size

    def push(self,st,x):
     if self.top>=len(self.st):
        print("the size is exceeded")
     self.top+=1
     self.st[self.top]=x


    def pop(self,st):
     if self.top==-1:
        print("stack is empty no elements to delete")
     self.top-=1

    def top(self,st):
     return self.st[self.top]
  
    def size(self,st):
     return self.top+1
    
    def isEmpty(self,st):
     if self.top==-1:
        return True
     else:
        return False
     
    def display(self,st):
     for i in range(self.top+1):
        print(self.st[i],end=" ")

import ast
operations = ast.literal_eval(input("Enter operations: "))
size = int(input("Enter stack size: "))
st = Stack(size)
for op in operations:
    if op == "isEmpty":
        print(st.isEmpty(st))
    elif op == "size":
        print(st.size(st))
    elif op == "display":
        st.display(st)
    elif op=="top":
        print(st.top(st))
    elif op=="pop":
        st.pop(st)
    elif op=="push":
        x = int(input("Enter element to push: "))
        st.push(st, x)



