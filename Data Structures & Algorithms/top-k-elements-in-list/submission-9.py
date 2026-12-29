from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # go through array once
        # use dictionary to keep track count of each num that appears
        # keep track of greatest count
        # initialize array with greatest count + 1 size
        # bucket sort
        # return from right until k is 0

        answerMap = {}
        greatestCount = 0

        for num in nums:
            if num in answerMap:
                answerMap[num] += 1
            else:
                answerMap[num] = 1

            # check greatest count every time, not just in the 'if'
            if answerMap[num] > greatestCount:
                greatestCount = answerMap[num]

        greatestCount += 1
        arr = [None] * greatestCount

        for answer in answerMap:
            count = answerMap[answer]
            if arr[count] is None:
                arr[count] = [answer]   # start a new list for this count
            else:
                arr[count].append(answer)  # add to the list if there's a tie

        answerArr = []
        j = len(arr) - 1  # counter for iterating array from the right side
        while k != 0 and j >= 0:
            if arr[j] is not None:
                for num in arr[j]:
                    answerArr.append(num)
                    k -= 1
                    if k == 0:
                        break
            j -= 1

        return answerArr