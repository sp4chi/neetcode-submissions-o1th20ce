class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        seen = dict()

        left = 0
        right = 0
        maxx = 0
        while right < n:
            if s[right] in seen:
                left = max(left, seen.get(s[right]) + 1)
            seen[s[right]] = right
            right += 1 
            maxx = max(maxx, right - left)

        return maxx