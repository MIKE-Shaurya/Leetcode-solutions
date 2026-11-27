class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        result= []
        prefix = 1
        suffix = 1

        for num in nums:
            result.append(prefix)
            prefix = prefix * num
        
        for i in range(len(nums)-1,-1,-1):
            result[i] = result[i] * suffix
            suffix = suffix * nums[i]

        return result