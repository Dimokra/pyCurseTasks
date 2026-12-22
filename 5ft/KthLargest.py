import heapq

class KthLargest:
    def __init__(self, k: int, nums: list[int]):
        self.k = k
        self.heap = []
        for x in nums:
            self.add(x)

    def add(self, val: int) -> int:
        if len(self.heap) < self.k:
            heapq.heappush(self.heap, val)
        elif val > self.heap[0]:
            heapq.heapreplace(self.heap, val)
        return self.heap[0]


kth = KthLargest(3, [4, 5, 8, 2])
print([kth.add(x) for x in [3, 5, 10, 9, 4]])

kth = KthLargest(4, [7, 7, 7, 7, 8, 3])
print([kth.add(x) for x in [2, 10, 9, 9]])