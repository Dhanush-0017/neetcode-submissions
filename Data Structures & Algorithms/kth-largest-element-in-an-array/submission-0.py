import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        q = []
        for i in range(k):
            heapq.heappush(q, nums[i])
        
        for j in range(k, len(nums)):
            if nums[j] > q[0]:
                heapq.heappop(q)
                heapq.heappush(q, nums[j])
        
        return q[0]
        