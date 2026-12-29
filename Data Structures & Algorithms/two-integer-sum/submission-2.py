from collections import defaultdict

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        d = defaultdict()

        for i in range(0, len(nums)):
            difference = target - nums[i]

            if difference in d:
                return [d[difference], i]
            else:
                d[nums[i]] = i
        
        return [0, 1]