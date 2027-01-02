class Solution:
    def __init__(self):
        self.v=[]
    def gen(self, s: str,a: int, b:int):
        if a==0 and b==0:
            self.v.append(s)
            return
        if a>0:
            self.gen(s+"(",a-1,b)
        if b>0 and b>a:
            self.gen(s+")",a,b-1)
    def generateParenthesis(self, n: int) -> list[str]:
        self.v=[]
        self.gen("",n,n)
        return self.v