"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if len(intervals) == 1:
            return 1
            
        intervals.sort(key=lambda x:x.start)
        rooms = 0

        prev = float('-inf')

        for i in intervals:
            if i.start < prev:
                rooms += 1
            prev = max(prev,i.end)
        
        return rooms