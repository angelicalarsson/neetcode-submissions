class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s = {ch: s.count(ch) for ch in dict.fromkeys(s)}
        t = {ch: t.count(ch) for ch in dict.fromkeys(t)}
        return s == t
