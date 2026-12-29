class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        answer = []

        for i, num in enumerate(nums):
            if num > 0:
                break

            # Skip duplicate elements
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            leftPointer = i + 1
            rightPointer = len(nums) - 1

            while leftPointer < rightPointer:
                sumNum = num + nums[leftPointer] + nums[rightPointer]

                if sumNum < 0:
                    leftPointer += 1
                elif sumNum > 0:
                    rightPointer -= 1
                else:
                    
                    answer.append([num, nums[leftPointer], nums[rightPointer]])

                    leftPointer += 1
                    rightPointer -= 1

                    
                    while leftPointer < rightPointer and nums[leftPointer] == nums[leftPointer - 1]:
                        leftPointer += 1

                   
                    while leftPointer < rightPointer and nums[rightPointer] == nums[rightPointer + 1]:
                        rightPointer -= 1

        return answer