class Solution:
    def mySqrt(self, x: int) -> int:
        if x<2:
            return x
        l,r=1,x//2
        ans=1
        while l<=r:
            m=l+(r-l)//2
            s=m*m
            if s==x:
                return m
            if s<x:
                ans=m
                l=m+1
            else:
                r=m-1
        return ans        