class Solution:
    def rob(self, nums: List[int]) -> int:
        return self.get_max(nums)

    def get_max(self, nums, idx=0, prev_one=0, prev_two=0):
        if idx == len(nums):
            return prev_one

        prev_one, prev_two = max(prev_two + nums[idx], prev_one), prev_one

        return self.get_max(nums, idx + 1, prev_one, prev_two)
