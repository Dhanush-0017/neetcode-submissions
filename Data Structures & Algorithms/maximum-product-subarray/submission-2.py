class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        maxPro = float('-inf')
        for i in range(len(nums)):
            prod = nums[i]
            for j in range(i+1, len(nums)):
                maxPro = max(prod, maxPro)
                prod = prod * nums[j]
            maxPro = max(prod, maxPro)
        return maxPro
        