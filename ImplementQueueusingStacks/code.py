"""
module
"""
class Node:
    """
    class
    """
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

class Stack:
    """
    class
    """
    def __init__(self):
        self.head = None

    def push(self, item):
        """
        method
        """
        self.head = Node(item, next = self.head)

    def pop(self):
        """
        method
        """
        val = self.head.val
        self.head = self.head.next
        return val

    def peek(self):
        """
        method
        """
        return self.head.val

    def empty(self):
        """
        method
        """
        return self.head is None

class MyQueue:
    """
    class
    """
    def __init__(self):
        self.stack_in = Stack()
        self.stack_out = Stack()

    def push(self, x: int) -> None:
        """
        method
        """
        self.stack_in.push(x)

    def pop(self) -> int:
        """
        method
        """
        if self.stack_out.empty():
            while not self.stack_in.empty():
                self.stack_out.push(self.stack_in.pop())
        return self.stack_out.pop()

    def peek(self) -> int:
        """
        method
        """
        if self.stack_out.empty():
            while not self.stack_in.empty():
                self.stack_out.push(self.stack_in.pop())
        return self.stack_out.peek()

    def empty(self) -> bool:
        """
        method
        """
        return self.stack_in.empty() and self.stack_out.empty()

# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()
