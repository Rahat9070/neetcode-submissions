from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Sort each string
        # Check if sorted string in dictionary
        # If not add it to dictionary
        # If so add it to array of strings

        d = defaultdict(list)
        for s in strs:
            so = "".join(sorted(s))

            if so not in d:
                d[so] = [s]
            else:
                d[so].append(s)
        
        return list(d.values())