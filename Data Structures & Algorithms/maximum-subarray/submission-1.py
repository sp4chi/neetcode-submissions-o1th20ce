class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        maxx = float('-inf')
        max_so_far = 0
        for i in nums:
            max_so_far = max(i, max_so_far + i)
            maxx = max(maxx, max_so_far)
        return maxx