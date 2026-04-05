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

class Queue:
    """
    class
    """
    def __init__(self):
        self.head = None
        self.tail = None

    def empty(self) -> bool:
        """
        method
        """
        return self.head is None

    def push(self, x: int) -> None:
        """
        method
        """
        new_node = Node(x)
        if self.head is None and self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def pop(self) -> int:
        """
        method
        """
        value_to_return = self.head
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        return value_to_return.val

class MyStack:
    """
    class
    """
    def __init__(self):
        self.first_queue = Queue()
        self.second_queue = Queue()

    def push(self, x: int) -> None:
        """
        method
        """
        self.second_queue.push(x)
        while not self.first_queue.empty():
            self.second_queue.push(self.first_queue.pop())
        self.second_queue, self.first_queue = self.first_queue, self.second_queue

    def pop(self) -> int:
        """
        method
        """
        return self.first_queue.pop()

    def top(self) -> int:
        """
        method
        """
        return self.first_queue.head.val

    def empty(self) -> bool:
        """
        method
        """
        return self.first_queue.empty()

# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()
