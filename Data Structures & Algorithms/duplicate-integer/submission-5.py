class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # go through array to identify any repeating characters
        # use set to store seen numbers
        # every current num, check to see if it has been seen 
        # no repeat = true
        # yes repeat = false

        seen = set()
        for num in nums:
            if num in seen:
                return True
            else: 
                seen.add(num)
        return False