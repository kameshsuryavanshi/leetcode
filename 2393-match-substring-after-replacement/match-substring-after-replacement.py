from collections import defaultdict
from typing import List

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        replacement_map = defaultdict(set)
        for old_char, new_char in mappings:
            replacement_map[old_char].add(new_char)
        
        for i in range(len(s) - len(sub) + 1):
            is_match = True
            for j in range(len(sub)):
                char_s = s[i + j]
                char_sub = sub[j]
                if char_s != char_sub and char_s not in replacement_map[char_sub]:
                    is_match = False
                    break
            if is_match:
                return True
        return False   