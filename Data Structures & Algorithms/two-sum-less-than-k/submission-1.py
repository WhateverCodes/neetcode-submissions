class Solution:
    def twoSumLessThanK(self, nums: List[int], k: int) -> int:
        nums.sort()
        ans = -1
        l = len(nums)
        for i in range(l-1) :
            for j in range(i+1, l) :
                t = nums[i]+nums[j]
                if t < k : ans = max(ans, t)
                elif t >= k : break
        return ans