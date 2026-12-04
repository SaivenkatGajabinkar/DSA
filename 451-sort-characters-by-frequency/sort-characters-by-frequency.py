class Solution:
    def frequencySort(self, s: str) -> str:
        ans=""
        hashmap={}
        for num in s:
            hashmap[num]=hashmap.get(num,0)+1
        for key,val in sorted(hashmap.items(),key=lambda x: x[1], reverse=True):
            for _ in range(val):
                ans+=key
        return ans