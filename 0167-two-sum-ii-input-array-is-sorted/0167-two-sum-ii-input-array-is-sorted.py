class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left = 0
        right = len(numbers) -1 

        while right > left:
            correct_sum = numbers[left] + numbers[right]

            if correct_sum == target:
                return left+1,right + 1
            elif correct_sum > target:
                right = right  - 1 
            else:
                left = left + 1 

