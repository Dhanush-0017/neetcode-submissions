import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.K = k
        self.que = []
        for num in nums:
            if len(self.que) < self.K:
                heapq.heappush(self.que, num)
            else:# len(self.que) >= self.K:
                if num > self.que[0]:
                    heapq.heappop(self.que)
                    heapq.heappush(self.que, num)     

    def add(self, val: int) -> int:
        if len(self.que) < self.K:
            heapq.heappush(self.que, val)
            return self.que[0]
        elif len(self.que) >= self.K:
            if val > self.que[0]:
                heapq.heappop(self.que)
                heapq.heappush(self.que, val)
        return self.que[0]



        
