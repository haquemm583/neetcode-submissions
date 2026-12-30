"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        si = sorted(intervals, key=lambda interval: interval.start)

        if len(si) <= 1:
            return True

        pst = si[0].start
        pet = si[0].end

        for i in range(1, len(si)):

            cst = si[i].start
            cet = si[i].end

            if cst < pet:
                return False
            else:
                pst = cst
                pet = cet
        return True
