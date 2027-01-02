class Solution:
    def secondHighest(self, s: str) -> int:
        v=[]
        for i in s:
            if i>='0' and i<='9':
                if int(i) not in v:
                    v.append(int(i))
        if len(v)<2:
            return -1
        else:
            return sorted(v)[-2]