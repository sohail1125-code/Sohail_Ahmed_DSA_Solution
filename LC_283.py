class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        zero = []
        non_zero = []

        for i in nums:
            if i == 0:
                zero.append(i)
            else:
                non_zero.append(i)

        nums[:] = non_zero + zero