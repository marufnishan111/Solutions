class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        c=[0]*200
        for i in s:
            c[ord(i)]+=1
        m=[]
        for i in c:
            if i:
                m.append(i)
        m.sort()
        d=len(set(s))-k
        if d<=0:
            return 0
        else:
            x=0
            for i in range(d):
                x+=m[i]
            return x
        