class Solution:
    def solve(self,ind,s,path,result):
        if ind == len(s):
            result.append(path.copy())
            return

        temp = ""

        for j in range(ind, len(s)):
            temp += s[j]

            if self.isPalindrome(temp):
                path.append(temp)

                self.solve(j + 1, s, path, result)

                path.pop()
    def isPalindrome(self,nums):
        if len(nums)==1:
            return True
        left=0
        right=len(nums)-1
        while left<=right:
            if nums[left]!=nums[right]:
                return False
            else:
                left+=1
                right-=1
        return True
    def partition(self, s: str) -> list[list[str]]:
        result=[]
        path=[]
        self.solve(0, s, path, result)
        return result