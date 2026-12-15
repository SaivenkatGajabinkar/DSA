class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        g.sort()
        s.sort()
        left=0
        right=0
        while left<len(s) and right < len(g):
            if s[left]<g[right]:
                left+=1
            else:
                left+=1
                right+=1
        return right

        