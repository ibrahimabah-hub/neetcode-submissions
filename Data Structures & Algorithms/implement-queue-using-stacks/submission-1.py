class MyQueue:

    def __init__(self):
        self.start = []
        self.end = []

    def push(self, x: int) -> None:
        self.start.append(x)
        
        

    def pop(self) -> int:
        if not self.end:
            while self.start:
                self.end.append(self.start.pop())
        return self.end.pop()

    def peek(self) -> int:
        if not self.end:
            while self.start:
                self.end.append(self.start.pop())
        return self.end[-1] if self.end else None
            

    def empty(self) -> bool:
        return True if not self.end and not self.start else False


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()