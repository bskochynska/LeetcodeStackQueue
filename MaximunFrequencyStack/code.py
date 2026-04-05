"""
module
"""
class Node:
    """
    class
    """
    def __init__(self, data, next=None):
        self.data = data
        self.next = next

class FreqStack:
    """
    class
    """
    def __init__(self):
        self.head = None

    def push(self, val: int) -> None:
        """
        method
        """
        self.head = Node(val, self.head)

    def pop(self) -> int:
        """
        method
        """
        if not self.head:
            return None

        max_frequency = 0
        probe = self.head
        while probe is not None:
            current_value = probe.data
            current_frequency = 0

            counter = self.head
            while counter is not None:
                if counter.data == current_value:
                    current_frequency += 1
                counter = counter.next

            if current_frequency > max_frequency:
                max_frequency = current_frequency
            probe = probe.next

        prev = None
        current_the_most_frequent = self.head

        while current_the_most_frequent is not None:
            frequency_check = 0
            temp = self.head
            while temp is not None:
                if temp.data == current_the_most_frequent.data:
                    frequency_check += 1
                temp = temp.next

            if frequency_check == max_frequency:
                val = current_the_most_frequent.data
                if prev is None:
                    self.head = current_the_most_frequent.next
                else:
                    prev.next = current_the_most_frequent.next
                return val
            prev = current_the_most_frequent
            current_the_most_frequent = current_the_most_frequent.next

# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()
