class Solution:
    def resultingString(self, s: str) -> str:
        stack=[]
        for ch in s:
            if stack:
                if (ord(ch)+1==ord(stack[-1])) or (ord(ch)-1==ord(stack[-1])) or (ch=='z' and stack[-1]=='a') or (ch=='a' and stack[-1]=='z'):
                    stack.pop()
                else:
                    stack.append(ch)
            else:
                stack.append(ch)
        return "".join(stack)

        