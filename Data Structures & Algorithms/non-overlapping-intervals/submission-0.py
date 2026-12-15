class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:

        #sort the intervals by the starting val
        intervals.sort(key=lambda x: x[0])

        #now that it is sorted, we perform greedy operation when we encounter an overlap, keeping the one htat ends the earliest
        removals = 0
        end_val = intervals[0][1]

        for i in range(1, len(intervals)):
            #check for overlap
            if intervals[i][0] < end_val:
                removals += 1
                if intervals[i][1] < end_val:
                    end_val = intervals[i][1]
            else:
                end_val = intervals[i][1]
        
        return removals

            
