class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #compare length, if length is diff false
        # use while loop to go through both
        # use separate dict to keep count letters
        # go through 1 of the strings again to compare against both dict
        # if any of the char in either dict dont match return false

        stringSLength = len(s)
        if stringSLength != len(t):
            return False

        i = 0
        dictS = {}
        dictT = {}
        while i < len(s):
            if s[i] in dictS:
                dictS[s[i]] += 1
            else:
                dictS[s[i]] = 1

            if t[i] in dictT:
                dictT[t[i]] += 1
            else:
                dictT[t[i]] = 1
            i += 1
        print(dictT)
        for charS in s:
            if charS not in dictT:

                print(charS)
                print("for loop if statement 1")
                return False
            if dictS[charS] != dictT[charS]:
                print("for loop if statement 2")
                return False 
        
        return True
