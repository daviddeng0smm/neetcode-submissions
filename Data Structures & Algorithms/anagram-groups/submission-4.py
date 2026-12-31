class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        answerDict = {}
        for word in strs:
            keyArray = [None] * 26
            #turn each word into an array with character count
            for char in word: 
                intValChar = ord(char) - ord('a')
                if keyArray[intValChar] is None:
                    keyArray[intValChar] = 1
                else:
                    keyArray[intValChar] += 1 
            keyArray = tuple(keyArray)
            #if keyArray in answerDict, add word to key
            if keyArray in answerDict:
                answerDict[keyArray].append(word)
            #else create a new array, put word inside array, put array in val of key
            else:
                answerDict[keyArray] = [word]

        return list(answerDict.values())
        