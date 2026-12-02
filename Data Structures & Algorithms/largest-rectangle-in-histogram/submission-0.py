class Solution:
    def nextSmallerEle(self, arr):
        ans = [0] * len(arr)
        stack = []
        for i in range(len(arr)-1, -1, -1):
            while stack and arr[stack[-1]] >= arr[i]:
                stack.pop()
            ans[i] = stack[-1] if stack else len(arr)
            stack.append(i)
        return ans

    def prevSmallerEle(self, arr):
        n = len(arr)
        stack = []
        ans = [0] * n
        for i in range(len(arr)):
            while stack and arr[stack[-1]] >= arr[i]:
                stack.pop()
            ans[i] = stack[-1] if stack else -1
            stack.append(i)
        return ans

    def largestRectangleArea(self, heights):
        nse = self.nextSmallerEle(heights)
        pse = self.prevSmallerEle(heights)
        maxArea = 0
        for i in range(len(heights)):
            area = heights[i] * (nse[i] - pse[i] - 1)
            maxArea = max(maxArea, area)

        return maxArea

      

        