class Solution:
    def secondHighest(self, s: str) -> int:
        
        arr = set()
        for ch in s:
            if ch.isnumeric():
                num = int(ch)
                arr.add(num)
        return sorted(arr)[-2] if len(arr) >= 2 else -1
