from collections import defaultdict
from typing import List

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Using defaultdict automatically creates a new list if a key doesn't exist yet
        anagram_map = defaultdict(list)
        
        for s in strs:
            # Sort the string to create a unique signature key
            # We convert it back to a tuple because lists/strings can't be dict keys directly
            sorted_key = tuple(sorted(s))
            
            # Group the original string under its sorted signature
            anagram_map[sorted_key].append(s)
            
        # Return just the grouped lists
        return list(anagram_map.values())
        