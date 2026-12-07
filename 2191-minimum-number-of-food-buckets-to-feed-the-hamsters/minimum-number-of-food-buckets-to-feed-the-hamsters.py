class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        hamsters = list(hamsters)
        n = len(hamsters)
        buckets = 0

        for i in range(n):
            if hamsters[i] == 'H':

                # Check if the hamster is already fed
                if i > 0 and hamsters[i - 1] == 'B':
                    continue

                # Prefer placing a bucket on the right
                if i + 1 < n and hamsters[i + 1] == '.':
                    hamsters[i + 1] = 'B'
                    buckets += 1

                # Otherwise, place a bucket on the left
                elif i > 0 and hamsters[i - 1] == '.':
                    hamsters[i - 1] = 'B'
                    buckets += 1

                # No available position for a bucket
                else:
                    return -1

        return buckets