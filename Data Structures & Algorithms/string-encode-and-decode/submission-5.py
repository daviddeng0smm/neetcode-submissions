class Solution:

    def encode(self, strs: List[str]) -> str:
        giantString = ''
        for word in strs:
            wordCount = len(word)
            giantString = giantString + "'" + str(wordCount) + "'" + word 
            
        return giantString
       
        
    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        i = 0
        print(s)
        #figure out the index of the word length
        #update index to next word index(end of current word index)
        #create a substring starting from end index of word length to end of word length
        #append to array
        #return array
        answer = []
        while i < len(s):
            numholder = ''
            while s[i+1] != "'":
                numholder = numholder + s[i+1]
                i+=1
            numholder = int(numholder)
            i+=2
            word = s[i:numholder+i]
            i+=numholder
            answer.append(word)

        return answer
