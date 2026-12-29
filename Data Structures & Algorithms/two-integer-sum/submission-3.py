class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i in range(len(nums)):
            if target - nums[i] in seen:
                answer = [i, seen[target - nums[i]]]
                answer.sort()
                return answer
            else:
                seen[nums[i]] = i
