class Solution:
    def calPoints(self, operations: List[str]) -> int:
        rec: list[int] = []

        for s in operations:
            if s == "+":
                rec.append(rec[-1] + rec[-2])
            elif s == "D":
                rec.append(rec[-1] * 2)
            elif s == "C":
                rec.pop()
            else:
                rec.append(int(s))

        return sum(rec)
