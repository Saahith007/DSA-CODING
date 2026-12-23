class Solution:
    def appealSum(self, s: str) -> int:
        last_seen = {}
        total = 0

        for i in range(len(s)):
            ch = s[i]
            last_seen[ch] = i

            for key,value in last_seen.items():
                total += value +1

        return total
