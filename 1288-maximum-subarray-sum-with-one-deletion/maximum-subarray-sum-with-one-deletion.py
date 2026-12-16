class Solution:
    def maximumSum(self, arr: list[int]) -> int:
        n = len(arr)
        if n == 1:
            return arr[0]

        one_del = float('-inf')
        no_del = arr[0]
        res = max(one_del,no_del)
        

        for i in range(1,n):
            one_del = max(one_del + arr[i],no_del)
            no_del = max(no_del+arr[i],arr[i])

            res  = max(res,no_del,one_del)

        return res


