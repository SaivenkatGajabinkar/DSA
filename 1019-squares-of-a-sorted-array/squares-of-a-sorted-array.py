class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        mini=min(nums,key=abs)
        ind=0
        ans=[mini**2]
        left=0
        right=0
        for i, num in enumerate(nums):
            if num==mini:
                left = i - 1
                right = i + 1
                break
        while left>=0 and right<len(nums):
            if abs(nums[left]) <= abs(nums[right]):
                ans.append(nums[left]**2)
                left-=1
            else:
                ans.append(nums[right]**2)
                right+=1
        while left >= 0:
            ans.append(nums[left]**2)
            left -= 1
            
        while right < len(nums):
            ans.append(nums[right]**2)
            right += 1
            
        return ans
        return ans