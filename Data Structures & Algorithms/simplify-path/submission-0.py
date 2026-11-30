class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        cur = ""
        for i in path + "/":
            if i == "/":
                if cur == "..":
                    if stack:
                        print("First Condition and the stack is not empty so we are poping out the last element in the stack")
                        stack.pop()
                        print(f"Stack: {stack}")
                elif cur != "" and cur != ".":
                    print("Second Condition Runs")
                    stack.append(cur)
                    print(f"Stack: {stack}")
                cur = ""
            else:
                cur += i
            print(f"Current: {cur}")

        return "/" + "/".join(stack)
        