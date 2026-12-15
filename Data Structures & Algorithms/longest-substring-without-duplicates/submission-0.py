class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        n = len(s)

        i = 0
        maxx = 1
        while i < n:
            if s[i] in seen:
                seen = set()
                seen.add(s[i])
            else:
                seen.add(s[i])   
            maxx = max(maxx, len(seen))
            i += 1

        return maxx