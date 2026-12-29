class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = 1
        answer = [1] * (len(nums))
        # create a list to hold answer
        # check the prefix 
        # for loop
        # if no prefix(first index) prefix = 1
        # create prefix = 1
        # prefix = current index value * prefix value
        for i in range(1,len(nums)):
            prefix *= nums[i-1]
            answer[i] = prefix
        print (answer)
        postfix = 1
        for i in range(len(nums)-2,-1,-1):
            postfix *= nums[i+1]
            print(postfix)
            answer[i] *= postfix
        return(answer)
            


