class Solution:
    def isPrefixString(self, s: str, w: list[str]) -> bool:
        m=''
        for i in w:
            if m==s:
                return True
            m+=i
        return True if m==s else False