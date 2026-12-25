class Solution:
    def getCommon(self, nums1: list[int], nums2: list[int]) -> int:
        left=0
        right=0
        if not nums1:
            return nums2[0]
        if not nums2:
            return nums1[0]
        
        while left<len(nums1) and right<len(nums2):
            if nums1[left]==nums2[right]:
                return nums1[left]
            elif nums1[left]<nums2[right]:
                left+=1
            else:
                right+=1
        return -1