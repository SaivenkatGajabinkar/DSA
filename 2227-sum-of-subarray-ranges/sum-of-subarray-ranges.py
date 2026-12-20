class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        ans=0
        for i in range(len(nums)):
            maxi=nums[i]
            mini=nums[i]
            for j in range(i,len(nums)):
                mini=min(mini,nums[j])
                maxi=max(maxi,nums[j])
                ans+=maxi-mini
        return ans