class Solution:
	def perfectSum(self, arr: list[int], target: int) -> int:
        total =0
        index = 0
        
        def backtrack(index,total):
            if index>=len(arr):
                if total == target:
                    return 1
                return 0
            if total>target:
                return 0
            sum = total+arr[index]
            pick = backtrack(index+1, sum)
            sum = total
            not_pick = backtrack(index+1,sum)
            return pick + not_pick
        return backtrack(index,total)
