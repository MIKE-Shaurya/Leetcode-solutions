class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        new_list = []

        for i in nums:
            new_list.append(i)
        
        for j in nums:
            new_list.append(j)
        return new_list