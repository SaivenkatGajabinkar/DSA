class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        hashmap={}
        for ch in s:
            hashmap[ch]=hashmap.get(ch,0)+1
        if len(hashmap)<=k:
            return 0
        freq=sorted(hashmap.values())
        remove=len(freq)-k
        ans=0
        for i in range(remove):
            ans+=freq[i]
        return ans