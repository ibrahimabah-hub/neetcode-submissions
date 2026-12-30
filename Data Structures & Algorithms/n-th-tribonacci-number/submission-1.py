class Solution:
    def tribonacci(self, n: int) -> int:
        if n ==0:
            return 0
        elif n==1:
            return 1
        elif n==2:
            return 1

        a = 1
        b = 1
        c = 2

        for i in range(2,n):
            cur = a + b + c
            a = b
            b = c
            c = cur

        return b

