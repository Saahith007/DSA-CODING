class Solution:
    def secondHighest(self, s: str) -> int:
        
        first = -1
        secound = -1
        for ch in s:
            if ch.isdigit():

                dig = int(ch)
                if dig > first:
                    
                    secound = first
                    first = dig
                elif dig < first and dig > secound:
                    secound = dig
                    
        return secound

                
