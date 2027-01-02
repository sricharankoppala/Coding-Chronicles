class Solution:
    def secondHighest(self, s: str) -> list:
        m = ""
        c = []
        for i in s:
            if i.isdigit():
                m+=i
        for i in m:
            c.append(int(i)) 

        if len(c)!=0:
            r = sorted(c,reverse = True)
            ma = max(r)

            while ma in r:
                r.remove(ma)  
                     
            if len(r) == 0:
                return -1
            return r[0]     
        return -1       

        # for i in c:
        #     if c.count(i) == len(c):
        #         return -1
        #         break
        # return r[1]                                                           