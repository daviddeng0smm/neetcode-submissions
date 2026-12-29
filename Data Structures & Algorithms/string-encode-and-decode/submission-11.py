class Solution:
    def encode(self, strs: List[str]) -> str: 
        answer = "" 
        for word in strs: 
            answer += (str(len(word))+ "#" + word) 
            print(answer) 
        return answer

    def decode(self, s: str) -> List[str]:
        answerArray: List[str] = []
        i = 0
        while i < len(s):

            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])  

            j += 1

            answerArray.append(s[j : j + length])

            i = j + length
        return answerArray