class Solution:
    def checkAnagrams(self, str1, str2):
        return sorted(str1) == sorted(str2)

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        answer = []
        if not strs:
            return []

        for item in strs:
            added = False
            for group in answer:
                added = False
                if self.checkAnagrams(group[0], item):
                    group.append(item)
                    added = True
                    break
                
            if added == False:
                tempGroup = [item]
                answer.append(tempGroup)
        return answer
