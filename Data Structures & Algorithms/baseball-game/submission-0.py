class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        for op in operations:
            if op == '+':
                total = 0
                if stack and len(stack) >= 2:
                    total = int(stack[-1]) + int(stack[-2])
                elif stack and len(stack) == 1:
                    total = int(stack[-1])
                stack.append(total)
            elif op == "D":
                if stack:
                    stack.append(2 * int(stack[-1]))
                else:
                    stack.append(0)
            elif op == "C":
                stack.pop()
            else:
                stack.append(int(op))

        return sum(stack)
                
        