class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
       s=[]
       for i in nums:
           s.append(i*i)
       s.sort()
       return s