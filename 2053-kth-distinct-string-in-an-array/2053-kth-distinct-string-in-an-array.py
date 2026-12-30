class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        hashmap={}
        ans=[]
        for ch in arr:
            hashmap[ch]=hashmap.get(ch,0)+1
        for key,val in hashmap.items():
            if val==1:
                ans.append(key)
        if len(ans)>=k:
            return ans[k-1]
        return ""