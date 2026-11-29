class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_dict = {}
        for i, num in enumerate(nums):
            req = target - num
            if req in nums_dict:
                return [nums_dict[req], i]
            nums_dict[num] = i

        