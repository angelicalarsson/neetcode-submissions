class Solution:
    def hammingWeight(self, n: int) -> int:
        ones: int = 0
        while n:
            ones += n % 2
            n = n >> 1
        return ones
