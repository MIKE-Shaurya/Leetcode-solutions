class Solution:
    def missingNumber(self, nums: List[int]) -> int:
       n =len(nums)
       tsum = (n*(n+1)) //2
       actual_sum = sum(nums) 
       return tsum - actual_sum