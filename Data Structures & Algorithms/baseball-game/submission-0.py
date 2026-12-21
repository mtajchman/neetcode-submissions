class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []

        for o in operations:
            if o == 'D' and len(stack) >= 1:
                stack.append(int(stack[-1])*2)
            elif o == 'C' and len(stack) >= 1:
                stack.pop()
            elif o == '+' and len(stack) >= 2:
                stack.append(int(stack[-1]) + int(stack[-2]))
            else: #int
                stack.append(int(o))

        return sum(stack)
        