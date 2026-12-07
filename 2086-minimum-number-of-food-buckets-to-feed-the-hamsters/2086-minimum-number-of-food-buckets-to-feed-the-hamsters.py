class Solution:
    def minimumBuckets(self, h: str) -> int:
        if "HHH" in h or "." not in h or len(h)>1 and (h[0]+h[1]=="HH" or h[-1]+h[-2]=="HH"):
            return -1
        return h.count("H")-h.count("H.H")