class Solution:
    def superPow(self, a: int, b: list[int]) -> int:
        s = ""
        for i in b:
            s+=str(i)

        c = int(s)


        m = 1337
        ans = 1
        while(c>0):
            if c%2==1:
                ans = (ans*a)%m
            a = (a*a)%m
            c = c//2

        return ans        
