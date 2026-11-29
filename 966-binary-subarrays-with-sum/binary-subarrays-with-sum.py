class Solution:
    def solve(self,nums,goal):
        cnt=0
        left=0
        windowsum=0
        n=len(nums)
        for right in range(len(nums)):
            if goal<0:
                return 0
            windowsum+=nums[right]

            while windowsum>goal:
                windowsum-=nums[left]
                left+=1
            cnt+=right-left+1
        return cnt
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:
        maxi=self.solve(nums,goal)-self.solve(nums,goal-1)
        return maxi
        