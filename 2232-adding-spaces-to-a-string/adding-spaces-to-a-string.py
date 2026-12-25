class Solution:
    def addSpaces(self, s: str, nums: list[int]) -> str:
        nums=set(nums)
        ans=[]
        for i,ch in enumerate(s):
            if i in nums:
                ans.append(" ")
            ans.append(ch)
        return "".join(ans)
            

