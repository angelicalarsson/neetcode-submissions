class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        return [v for i, v in enumerate(nums)] * 2
