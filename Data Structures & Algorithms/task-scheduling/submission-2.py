from collections import Counter
import heapq

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        max_heap = [-cnt for cnt in Counter(tasks).values()]
        heapq.heapify(max_heap)
        time = 0

        que = deque()

        while max_heap or que:

            time += 1

            if max_heap:

                cnt = heapq.heappop(max_heap) + 1
        
                if cnt != 0:

                    que.append([cnt, time + n])

            if que and que[0][1] == time:

                cnt = que.popleft()[0]
                heapq.heappush(max_heap, cnt)

        return time