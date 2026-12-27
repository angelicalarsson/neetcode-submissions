class Solution:
    def search(self, nums: List[int], target: int) -> int:
        start, end = 0, len(nums) - 1

        while start <= end:
            mid = (start + end) // 2
            n = nums[mid]

            if n == target:
                return mid

            if n > target:
                end = mid - 1
            else:
                start = mid + 1
        return -1
