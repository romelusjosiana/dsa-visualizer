# Stack implementation using a list

class Stack:
    def __init__(self):
        self.items = []

    # Add an element to the top
    def push(self, element):
        self.items.append(element)

    # Remove and return the top element
    def pop(self):
        if self.is_empty():
            return "Stack Underflow"
        return self.items.pop()

    # View the top element
    def peek(self):
        if self.is_empty():
            return "Stack is empty"
        return self.items[-1]

    # Check if stack is empty
    def is_empty(self):
        return len(self.items) == 0

    # Get stack size
    def size(self):
        return len(self.items)

    # Print stack contents
    def print_stack(self):
        print(" ".join(map(str, self.items)))
# Testing the stack
stack = Stack()

stack.push(10)
stack.push(20)
stack.push(30)

print("Top element:", stack.peek())  # 30

stack.pop()

print("After pop:")
stack.print_stack()  # 10 20

print("Stack size:", stack.size())  # 2
