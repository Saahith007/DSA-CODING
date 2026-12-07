class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        buck = list(hamsters)
        count = 0

        for i in range(len(hamsters)):
            if buck[i] == 'H':
                if i > 0 and buck[i-1] == 'B':
                    continue
                if i < len(hamsters)-1 and hamsters[i+1] == '.':
                    buck[i+1] = 'B'
                    count+=1

                elif i > 0 and hamsters[i-1] == '.':
                    buck[i-1] = 'B'
                    count+=1

                else:
                    return -1
                
        return count

