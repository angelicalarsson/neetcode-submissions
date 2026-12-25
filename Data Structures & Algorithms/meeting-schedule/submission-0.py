"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""


class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:

        intervals.sort(key=lambda x: x.start)

        for idx in range(1, len(intervals)):
            left = intervals[idx - 1]
            right = intervals[idx]

            if left.end > right.start:
                return False

        return True
