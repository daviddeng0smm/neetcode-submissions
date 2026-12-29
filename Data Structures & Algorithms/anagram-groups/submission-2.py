class Solution:
    def checkAnagram(self, word1, word2) -> bool:
        return sorted(word1) == sorted(word2)
        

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
                
            
                




