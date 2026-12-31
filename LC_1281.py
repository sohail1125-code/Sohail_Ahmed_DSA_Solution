class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        s=str(n)
        mul=1
        add=0
        i=0
        while i<len(s):
            mul=mul*int(s[i])
            add=add+int(s[i])
            i+=1
        return mul-add