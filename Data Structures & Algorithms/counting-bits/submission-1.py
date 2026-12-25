class Solution:
    def countBits(self, n: int) -> List[int]:
        count = []

        for i in range(0, n + 1):
            ones = 0
            k = i
            while k:
                ones += k % 2
                k = k >> 1
            count.append(ones)

        return count
