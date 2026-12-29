class Solution:
    def encode(self, strs: List[str]) -> str:
        # Slightly cleaner/faster build:
        return "".join(f"{len(word)}#{word}" for word in strs)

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