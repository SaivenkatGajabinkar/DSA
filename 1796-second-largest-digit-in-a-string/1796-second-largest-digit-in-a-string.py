class Solution:
    def secondHighest(self, s: str) -> int:
        hashset=set()
        for ch in s:
            if ch.isdigit():
                hashset.add(int(ch))
        if len(hashset)>=2:
            return sorted(hashset)[-2]
        else:
            return -1
        