class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counter = {}
    
        for num in nums:
            if num in counter:
                counter[num] += 1
            else:
                counter[num] = 1
        
        sorted_nums = sorted(counter, key=counter.get, reverse=True)

        return sorted_nums[:k]