class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sDict = {}
        tDict = {}

        sLen = len(s)
        tLen = len(t)

        if sLen != tLen:
            return False
        
        for i in range(sLen):
            if s[i] in sDict:
                sDict[s[i]] += 1
            else: 
                sDict[s[i]] = 1
            if t[i] in tDict:
                tDict[t[i]] += 1
            else:
                tDict[t[i]] = 1
        print(sDict)
        for char in s:
            
            if char not in sDict or char not in tDict:
                
                return False
            elif sDict[char] != tDict[char]:
                print("gets here")
                return False
        return True