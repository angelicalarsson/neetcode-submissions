class Solution:
    def climbStairs(self, n: int) -> int:
        i = j = 1

        for _ in range(n - 1):
            temp = j
            j += i
            i = temp

        return j
