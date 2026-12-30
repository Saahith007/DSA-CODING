class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = Counter(arr)
        nums = []

        for key, value in freq.items():
            if value == 1:
                nums.append(key)

        if k <= 0 or k > len(nums):
            return ""

        return nums[k - 1]

            
                