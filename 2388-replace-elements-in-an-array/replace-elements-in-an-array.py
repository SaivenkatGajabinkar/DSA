class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        dict={}
        for i in range(len(nums)):
            dict[nums[i]]=i
        for k,v in operations:
            nums[dict[k]]=v
            dict[v] =dict[k] 
            del dict[k]
        return nums
        