class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        stones = [-1*stone for stone in stones]
        heapq.heapify(stones)

        while len(stones) > 1:
            x, y = -1*heapq.heappop(stones), -1*heapq.heappop(stones)
            if x == y:
                continue
            
            heapq.heappush(stones, -1*(abs(x - y)))

        if stones:
            return -1*stones[-1]
        else:
            return 0

        