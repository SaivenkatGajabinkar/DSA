class Solution:
    def removeDuplicates(self, s: str) -> str:
        stk=[]
        for ch in s:
            if len(stk)==0:
                stk.append(ch)
            else:
                last=stk.pop()
                if last==ch:
                    continue
                else:
                    stk.append(last)
                    stk.append(ch)
        return "".join(stk)

        