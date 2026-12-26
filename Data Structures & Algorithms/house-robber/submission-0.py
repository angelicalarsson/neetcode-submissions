class Solution:
    def rob(self, nums: List[int]) -> int:
        return self.get_max(nums, 0)

    def get_max(self, nums: List[int], idx: int) -> int:
        if idx >= len(nums):
            return 0

        skip = self.get_max(nums, idx + 1)
        rob = nums[idx] + self.get_max(nums, idx + 2)

        return max(rob, skip)
