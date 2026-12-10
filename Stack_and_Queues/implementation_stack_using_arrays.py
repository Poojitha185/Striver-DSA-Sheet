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

size=int(input("enter the size of stack: "))
st=Stack(size)



