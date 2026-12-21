class MinStack:

    def __init__(self):
        self.stack = []
        self.minvals = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        # if self.minvals:
        #     self.minvals.append(min(val, self.minvals[-1]))
        val = min(val, self.minvals[-1] if self.minvals else val)
        self.minvals.append(val)

    def pop(self) -> None:
        self.stack.pop()
        self.minvals.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minvals[-1]
        
        
