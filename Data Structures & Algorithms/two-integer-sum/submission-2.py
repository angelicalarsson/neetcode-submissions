class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_dict = {}

        for i, n in enumerate(nums):
            j = num_dict.get(target - n, -1)
            if j != -1:
                return [j, i]
            num_dict.update({n: i})

        return []
