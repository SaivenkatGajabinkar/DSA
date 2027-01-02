class Solution:
    def secondHighest(self, s: str) -> int:
        largest=-1
        sec_largest=-1
        for ch in s:
            if ch.isdigit():
                digit=int(ch)
                if digit > largest:
                    sec_largest=largest
                    largest=digit
                if digit > sec_largest and digit < largest:
                    sec_largest=digit
        return sec_largest
        