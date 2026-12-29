class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dicts = {}

        for i in range(len(nums)):
            needToFind = target - nums[i]
            if needToFind in dicts:
                return [dicts[needToFind], i]
            else:
                dicts[nums[i]] = i

        return [0,0]