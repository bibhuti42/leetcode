from typing import List

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        allowed = set((old, new) for old, new in mappings)

        n = len(s)
        m = len(sub)

        for i in range(n - m + 1):
            matched = True

            for j in range(m):
                if s[i + j] != sub[j] and (sub[j], s[i + j]) not in allowed:
                    matched = False
                    break

            if matched:
                return True

        return False