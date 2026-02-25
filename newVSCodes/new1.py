"""class stack:
    def __init__(self):
        self.stack=[]
    def push(self, item):
        self.stack.append(item)
    def is_empty(self):
        return len(self.stack) == 0
    def pop(self):
        if not self.is_empty():
            return self.stack.pop()
        else:
            return "Stack is empty"
    def peek(self):
        if not self.is_empty():
            return self.stack[-1]
        else:
            return "Stack is empty"
    def size(self):
        return len(self.stack)
s= stack()
s.push(15)
s.push(20)
s.push(35)
print(s.peek())
s.pop()
print(s.size())
s.push(5)
print(s.peek())
print(s.is_empty())
"""
from collections import deque
stack= deque()
stack.append(10)
stack.append(20)
stack.append(30)
print(stack.pop())
top = stack[-1] 
print("Top element is", top)
size = len(stack)
print("Size of stack is", size)