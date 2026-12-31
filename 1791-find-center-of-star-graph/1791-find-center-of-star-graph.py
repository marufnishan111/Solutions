class Solution:
    def findCenter(self, s: list[list[int]]) -> int:
        if s[0][0] in s[1]:
            return s[0][0]
        else:
            return s[0][1]