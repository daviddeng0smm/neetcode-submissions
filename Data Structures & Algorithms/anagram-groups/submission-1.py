class Solution:
    def checkAnagram(self, word1, word2) -> bool:
        if len(word1) != len(word2):
            return False
        word1Dict = {}
        word2Dict = {}

        for i in range(len(word1)):
            if word1[i] in word1Dict:
                word1Dict[word1[i]] += 1
            else:
                word1Dict[word1[i]] = 1

            if word2[i] in word2Dict:
                word2Dict[word2[i]] += 1
            else:
                word2Dict[word2[i]] = 1
        print(word1Dict)
        
        for char in word1:
            if char not in word1Dict or char not in word2Dict:
                return False
            if word1Dict[char] != word2Dict[char]:
                return False
        return True
    
    

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # return a list
        #use a list to store a list of anagrams called seen
        # go through strs

        # for every word we see, we want to see if a corresponding anagram exist
        # we check if the anagram of the word exist in seen (call helper function)
        # make helper function checkAnagram
        answers = []
        flag = True
        for i in range(len(strs)):
            for j in range(len(answers)): #matches word to every list in answers
                if self.checkAnagram(answers[j][0], strs[i]): # if word finds corresponding anagrams(s), append
                    
                    answers[j].append(strs[i])
                    flag = False
                    break
            if flag:
                answers.append([strs[i]])
            flag = True
        return answers
                
            
                




