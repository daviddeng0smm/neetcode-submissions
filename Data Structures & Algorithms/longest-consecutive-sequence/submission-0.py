class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums = set(nums)
        longest = 0

        for num in nums:
            if num - 1 not in nums:
                current_length = 1
                temp = num + 1
                while temp in nums:
                    current_length += 1
                    temp += 1
                longest = max(current_length, longest)
        return longest
