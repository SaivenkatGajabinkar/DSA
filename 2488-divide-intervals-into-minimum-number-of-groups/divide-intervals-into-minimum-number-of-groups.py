class Solution:
    def minGroups(self, nums: list[list[int]]) -> int:
        starts = sorted(interval[0] for interval in nums)
        ends = sorted(interval[1] for interval in nums)
        cnt=0
        maxi=0
        left=0
        right=0
        while left<len(starts) and right<len(ends):
            if starts[left]<=ends[right]:
                cnt+=1
                left+=1
                maxi=max(maxi,cnt)
            else:
                cnt-=1
                right+=1
        return maxi
            