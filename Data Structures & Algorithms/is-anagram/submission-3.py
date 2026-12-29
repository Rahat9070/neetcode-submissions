from collections import defaultdict

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        l = defaultdict()

        for c in s:
            if l.get(c):
                l[c] += 1
            else:
                l[c] = 1
        
        for d in t:
            if not l.get(d):
                return False
            else:
                if l[d] <= 0:
                    return False
                else:
                    l[d] -= 1
        
        if sum(l.values()) == 0:
            return True
        else:
            return False