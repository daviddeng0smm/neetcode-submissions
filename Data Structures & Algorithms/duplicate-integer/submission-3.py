class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        originalNumSize = len(nums)
        newNumsLength = len(set(nums))
        if originalNumSize != newNumsLength:
            return True
        return False