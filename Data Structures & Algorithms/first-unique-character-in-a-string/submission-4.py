class Solution:
    def firstUniqChar(self, s: str) -> int:
        freqs = defaultdict(int)
        for ch in s:
            freqs[ch] += 1

        for i, ch in enumerate(s):
            if freqs[ch] == 1:
                return i

        return -1
