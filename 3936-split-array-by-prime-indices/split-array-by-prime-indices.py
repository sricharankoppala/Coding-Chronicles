class Solution:
    def splitArray(self, nums: List[int]) -> int:
        n = len(nums)

        prime = [True] * n
        prime[0] = False
        

        if n > 1:
            prime[1] = False

        for i in range(2, int(n**0.5) + 1):
            if prime[i]:
                for j in range(i*i,n,i):
                    prime[j] = False

        s1 = 0
        s2 = 0

        for i in range(n):
            if prime[i]:
                s1+=nums[i]
            else:
                s2+=nums[i]

        return abs(s1-s2)