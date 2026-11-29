class Solution:
    def solve(self,nums,k):
        left=0
        windowsum=0
        cnt=0
        for right in range(len(nums)):
            windowsum+=nums[right]
            if k <0:
                return 0
            while windowsum>k:
                windowsum-=nums[left]
                left+=1
            cnt+=right-left+1
        return cnt

    def numberOfSubarrays(self, num: list[int], k: int) -> int:
        n=len(num)
        nums=[1 for _ in range(n)]
        for i in range(len(num)):
            if num[i]%2==0:
                nums[i]=0
        ans=self.solve(nums,k)-self.solve(nums,k-1)
        return ans

        