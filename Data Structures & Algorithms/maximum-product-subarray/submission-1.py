class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        maxPro = float('-inf')
        for i in range(len(nums)):
            prod = nums[i]
            for j in range(i+1, len(nums)):
                prod = prod * nums[j]
                maxPro = max(prod, maxPro)
            maxPro = max(prod, maxPro)
        return maxPro
        