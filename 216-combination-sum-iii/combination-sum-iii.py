class Solution:
    def solve(self,ind,nums,k,needed,subset,sumi,result):
        if len(subset)>k:
            return 
        if len(subset)==k and sumi==needed:
            result.append(subset.copy())
            return 
        if ind >= len(nums):
            return
        subset.append(nums[ind])
        self.solve(ind+1,nums,k,needed,subset,sumi+nums[ind],result)
        subset.pop()
        self.solve(ind+1,nums,k,needed,subset,sumi,result)

    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        arr=[1,2,3,4,5,6,7,8,9]
        subset=[]
        sumi=0
        result=[]
        self.solve(0,arr,k,n,subset,sumi,result)
        return result
