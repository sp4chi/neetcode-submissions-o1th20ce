class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        seen = set()

        i = 0
        maxx = 0
        while i < n:
            if s[i] in seen:
                while s[i] in seen:
                    seen.pop()
                seen.add(s[i])
            else:
                seen.add(s[i])   
            maxx = max(maxx, len(seen))
            i += 1

        return maxx