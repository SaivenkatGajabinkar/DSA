class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        length = n * min(a, b, c)
        low=0
        high=length
        ans=0
        import math
        def lcm(x,y):
            return (x*y)//math.gcd(x,y)
        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(ab, c)

        def count(mid):
            return (mid // a + mid // b + mid // c
                    - mid // ab - mid // bc - mid // ac
                    + mid // abc)
        while low<=high:
            mid=(low+high)//2
            if count(mid)>=n:
                ans=mid
                high=mid-1
            else:
                low=mid+1
        return ans

        