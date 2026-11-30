class Solution:
    def canAliceWin(self, n: int) -> bool:
        alice=True
        remove=10
        while n>=remove:
            n=n-remove
            remove-=1
            alice=not alice
        return not alice
        