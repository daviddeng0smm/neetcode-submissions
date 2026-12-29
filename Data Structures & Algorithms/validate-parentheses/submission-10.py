class Solution:
    def isValid(self, s: str) -> bool:
        # go through the array
        # we continue to add a character if its opening (,{,[ to stack
        # we stop when we find closing ),},] and check if last character appended to stack matches
        # if it doesnt we return false, if it does we do nothing
        # if we are able to make it to the end, we return True
        stack = []

        match = { ')':'(' , '}':'{', ']':'[' }
        for char in s:
            if char in match: #closing tag
                if not stack or stack[-1] != match[char]:
                    return False
                stack.pop()
            else:
                stack.append(char)
        return not stack
                    

            

        
        

