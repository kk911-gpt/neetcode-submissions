class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result=[]
        current=[]

        def backtrack(index):
            if index == len(nums):
                result.append(current.copy())
                return
            for i in range (index, len(nums)):
                if i >index and nums[i]==nums[i-1]:
                    continue
                current.append(nums[i])
                backtrack(i+1)
                current.pop()
            result.append(current.copy())
        backtrack(0)
        return result