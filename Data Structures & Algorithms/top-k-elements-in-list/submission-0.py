class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if not nums:
            return
        dictionary = {}
        for num in nums:
            if num in dictionary.keys():
                dictionary[num]+=1
            else:
                dictionary[num] = 1
        

        sortedDict = sorted(dictionary.items(), key=lambda x: x[1], reverse = True)
        answer = []
        for i in range(k):
            answer.append(sortedDict[i][0])
        
        return answer