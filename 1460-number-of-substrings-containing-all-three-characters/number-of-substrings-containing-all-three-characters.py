class Solution:
    def numberOfSubstrings(self, nums: str) -> int:
        a=-1
        b=-1
        c=-1
        cnt=0
        for i in range(len(nums)):
            if nums[i]=='a':
                a=i
            if nums[i]=='b':
                b=i
            if nums[i]=='c':
                c=i
            if a!=-1 and b!=-1 and c!=-1:
                stI=min(a,b,c)
                endI=max(a,b,c)
                cnt+=stI+1
        return cnt
        