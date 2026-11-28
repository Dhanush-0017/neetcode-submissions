class MinStack:

    def __init__(self):
        self.stack = []
        self.mini = float('inf')

    def push(self, val: int) -> None:
        if self.stack:
            self.mini = min(self.stack[-1][1], val)
        else:
            self.mini = val
        self.stack.append([val, self.mini])
        
    def pop(self) -> None:
        if self.stack:
            del self.stack[-1]
        

    def top(self) -> int:
        if self.stack:
            return self.stack[-1][0]
        

    def getMin(self) -> int:
        return self.stack[-1][1]


        
