class Solution:
    def solve(self,ind,subset,nums,target,result):
        if ind>=len(nums) or target<0:
            return 
        if target==0:
            result.append(subset.copy())
            return 
        subset.append(nums[ind])
        self.solve(ind,subset,nums,target-nums[ind],result)
        subset.pop()
        self.solve(ind+1,subset,nums,target,result)
    
    def combinationSum(self, nums: list[int], target: int) -> list[list[int]]:
        result=[]
        self.solve(0,[],nums,target,result)
        return result
        