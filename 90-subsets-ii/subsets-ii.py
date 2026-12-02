class Solution:
    def solve(self,ind,nums,subset,result,sumi):
        if ind>=len(nums):
            result.add(tuple(sorted(subset.copy())))
            return
        subset.append(nums[ind])
        self.solve(ind+1,nums,subset,result,sumi+nums[ind])
        subset.pop()
        self.solve(ind+1,nums,subset,result,sumi)
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        result=set()
        subset=[]
        self.solve(0,nums,subset,result,0)
        return [list(x) for x in result]
        