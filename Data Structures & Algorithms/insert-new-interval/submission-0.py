class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:

        result = []
        inserted = False
        
        # Phase 1 - append non overlapping intervals strictly before new interval
        for s,e in intervals:
            if e < newInterval[0]:
                result.append([s,e])

        # Phase 2 - merge overlapping intervals with new interval
            elif s <= newInterval[1]:
                newInterval[0] = min(s,newInterval[0])
                newInterval[1] = max(e,newInterval[1])

        # Phase 3 - append non overlapping intervals strictly after new interval
            else :
                # safe append of merged intervals
                if not inserted:
                    result.append(newInterval) 
                    inserted = True
                result.append([s,e])

        if not inserted:
            result.append(newInterval)
        return result