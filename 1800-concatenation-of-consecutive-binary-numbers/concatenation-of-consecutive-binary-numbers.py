class Solution:
    def binary(self, n: int) -> str:
        b = ""

        while(n):
            r = n%2
            b+=str(r)
            n//=2
        
        bi = b[::-1]
        return bi

    def concatenatedBinary(self, n: int) -> int:
        m = 10**9+7
        ans = ""

        for i in range(1,n+1):
            ans+=self.binary(i)

        a = int(ans,2)%m
        return int(a)   