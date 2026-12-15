class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        seen = dict()
        i = 0
        left = 0
        right = 0
        maxx = 0
        while i < n:
            if s[i] in seen:
                left = max(left,seen.get(s[i]) + 1)
            seen[s[i]] = right
            right += 1 
            maxx = max(maxx, right - left)
            i += 1

        return maxx