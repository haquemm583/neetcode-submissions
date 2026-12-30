"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

import heapq

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:

        if len(intervals) == 0:
            return 0
        if len(intervals) == 1:
            return 1
        
        intervals.sort(key=lambda interval: interval.start)

        pst = intervals[0].start
        pet = intervals[0].end

        rooms = 1

        heap = []

        heapq.heappush(heap, pet)

        for i in range(1, len(intervals)):

            cst = intervals[i].start
            cet = intervals[i].end

            if cst < pet and (heap and heap[0] > cst):
                rooms += 1
                heapq.heappush(heap, cet)
            else:
                if heap:
                    heapq.heappop(heap)
                    heapq.heappush(heap, cet)
            
            pst = cst
            pet = cet

        return rooms