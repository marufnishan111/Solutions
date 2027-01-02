class Solution:
    def __init__(self):
        self.v=[]
    def gen(self,a:list[int],i:int,b:list[int]):
        if i==len(b):
            if sorted(a) not in self.v:
                self.v.append(sorted(a))
            return
        self.gen(a,i+1,b)
        self.gen(a+[b[i]],i+1,b)
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        self.v=[]
        self.gen([],0,nums)
        return self.v