class Solution:
    def trailingZeroes(self, n: int) -> int:
        c=0
        for i in range(1,n+1):
            while i%5==0:
                c+=1
                i=i//5
        return c
