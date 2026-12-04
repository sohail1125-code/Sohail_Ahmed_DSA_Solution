class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
       for r in range(len(nums)):
           for c in range(r+1,len(nums)):
               if nums[r]+nums[c]==target:
                   return[r,c]