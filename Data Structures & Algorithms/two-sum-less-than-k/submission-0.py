class Solution:
    def twoSumLessThanK(self, nums: List[int], k: int) -> int:
        nums.sort()
        ans = -1
        l = len(nums)
        for i in range(l-1) :
            for j in range(i+1, l) :
                if nums[i]+nums[j] < k : ans = max(ans, nums[i]+nums[j])
        return ans