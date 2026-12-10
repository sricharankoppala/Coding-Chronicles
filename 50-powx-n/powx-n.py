class Solution:
    def myPow(self, x: float, n: int) -> float:
        ans = 1
        
        neg = False

        if n < 0:
            neg = True
            n = -n


        while(n>0):
            if n%2==1:
                ans = ans*x

            x = x*x
            n = n//2

        if neg:
            ans = 1/ans

        return ans    