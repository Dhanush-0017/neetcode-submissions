class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        ans = [0] * n
        stack = []
        for i in range(n):
            while stack and stack[-1][0] <= temperatures[i]:
                ele = stack.pop()
                index = i - ele[1]
                ans[ele[1]] = index
            
            stack.append([temperatures[i], i])
        
        return ans
            



        