class Solution:
    def hIndex(self, nums: list[int]) -> int:
        left=0
        right=len(nums)-1
        ans=0
        while left<=right:
            mid=(left+right)//2
            if nums[mid]>=len(nums)-mid:
                ans=len(nums)-mid
                right=mid-1
            else:
                left=mid+1
        return ans