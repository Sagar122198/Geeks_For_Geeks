class Solution:
    def checkSubsequenceSum(self, arr, k):
        result = []
        index = 0
        total = 0
        subset = []
        
        def backtrack(index, total, subset):
            if total == k:
                result.append(subset.copy())
                return True
            elif total > k: return False
            if index >= len(arr): return False
            subset. append(arr[index])
            Sum = total + arr[index]
            pick = backtrack(index + 1, Sum, subset)
            if pick == True:
                return True
            e = subset.pop()
            Sum = total
            not_pick = backtrack(index + 1, Sum, subset)
            return not_pick
        return backtrack(index,total,subset)
