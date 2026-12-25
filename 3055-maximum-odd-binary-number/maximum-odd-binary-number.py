class Solution:
    def maximumOddBinaryNumber(self, s: str) -> str:
        nums=[ch for ch in s]
        left=0
        right=len(nums)-2
        nums=sorted(nums)
        while left<right:
            nums[left],nums[right]=nums[right],nums[left]
            left+=1
            right-=1
        return ''.join(nums)