class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        nums.sort()
        l = len(nums)
        twice = -1
        for i in range(l) :
            if nums[i] == nums[i+1] :
                twice = nums[i]
                break
        nope = ((l*(l+1))//2) - sum(nums) + twice
        ans = [twice, nope]
        return ans