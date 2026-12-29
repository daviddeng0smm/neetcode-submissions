class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #use a dictionary to hash what we have seen (value:index)
        dict = {}
        for i in range(len(nums)):
            if(target-nums[i]) in dict:
                return [dict[target-nums[i]], i]
            else:
                dict[nums[i]] = i