class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        new_list= []
        total = 0

        for i in nums:
            total = total + i
            new_list.append(total)

        return new_list