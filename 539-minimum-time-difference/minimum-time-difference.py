import heapq
class Solution:
    def findMinDifference(self, timePoints: list[str]) -> int:
        heap=[]
        heapq.heapify(heap)

        for time in timePoints:
            times=time.split(":")
            hours=int(times[0])
            totalhours=int(times[0])*60 + int(times[1])
            heapq.heappush(heap, totalhours)
        
        res=24*60
        prev=heapq.heappop(heap)
        first=prev
        while heap:
            current=heapq.heappop(heap)
            res=min(res, current-prev)
            prev=current
        res=min(res, first+24*60-prev)
        return res


