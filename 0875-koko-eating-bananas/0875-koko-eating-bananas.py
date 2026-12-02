class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        l,r=1,max(piles)
        while l<r:
            m=(l+r)//2
            t=0
            for i in piles:
                t+=(i+m-1)//m
            if t<=h:
                r=m
            else:
                l=m+1
        return l