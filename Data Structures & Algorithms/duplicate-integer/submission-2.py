from collections import defaultdict

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        l = defaultdict(int)

        for n in nums:
            if l.get(n):
                return True
            else:
                l[n] = 1
        return False