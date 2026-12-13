class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        maxi=0
        sec_maxi=0
        for i in range(len(nums)):
            if abs(nums[i])>maxi:
                sec_maxi=maxi
                maxi=abs(nums[i])
            elif abs(nums[i])>sec_maxi:
                sec_maxi=abs(nums[i])
        return abs(maxi)*abs(sec_maxi)*(10**5)
        