class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        n = len(intervals)

        intervals.sort(key=lambda x:x[0])
        
        ans = []

        prev = float('-inf')
        for s,e in intervals:
            if s <= prev:
                prev = max(prev,e)
                ans[-1][1] = max(ans[-1][1],e)
            else:
                prev = e
                ans.append([s,e])
        return ans