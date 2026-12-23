class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        total = 0
        current = 0

        for i, ch in enumerate(s):

            # Calculate additional appeal contributed by ch
            current += i - last.get(ch, -1)

            # Add appeal of all substrings ending at index i
            total += current

            # Update last occurrence
            last[ch] = i

        return total