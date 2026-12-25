class Solution:
    def minimumAbsDifference(self, arr: List[int]) -> List[List[int]]:
        arr.sort()
        gap = arr[1] - arr[0]
        out = []

        for i in range(1, len(arr)):
            gap = min(arr[i] - arr[i - 1], gap)

        for a, b in zip(arr, arr[1:]):
            if b - a == gap:
                out.append([a, b])

        return out
