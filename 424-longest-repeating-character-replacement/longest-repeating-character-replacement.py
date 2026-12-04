class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left=0
        hashmap={}
        maxi=0
        ans=0
        for right in range(len(s)):
            hashmap[s[right]]=hashmap.get(s[right],0)+1
            maxi=max(maxi,hashmap[s[right]])
            while (right-left+1) - maxi>k:
                hashmap[s[left]]-=1
                left+=1
            ans=max(ans,right-left+1)
        return ans