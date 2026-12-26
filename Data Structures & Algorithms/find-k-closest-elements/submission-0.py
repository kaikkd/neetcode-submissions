class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        res = []
        heap = []

        for n in arr:
            dis = (n - x) ** 2
            heap.append((dis, n))
        
        heapq.heapify(heap)
        while k and heap:
            k -= 1
            _, n = heapq.heappop(heap)
            res.append(n)
        
        return sorted(res)