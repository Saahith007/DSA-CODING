class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        intervals = []

        for i in range(n):
            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = min(n - 1, i + lights[i])
                intervals.append([left, right])
        
        intervals.sort()

        merged = []

        for left, right in intervals:
            if not merged or left > merged[-1][1] + 1:
                merged.append([left, right])
            else:
                merged[-1][1] = max(merged[-1][1], right)

        ans = 0
        prev = -1

        for left, right in merged:
            gap = left - prev - 1
            ans += (gap + 2) // 3
            prev = right

        gap = n - prev - 1
        ans += (gap + 2) // 3

        return ans