class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""
        for word in strs:
            lengthOfString = len(word)
            encoded_str += f"{lengthOfString}#{word}"
        return encoded_str

    def decode(self, s: str) -> List[str]:
        i = 0
        words = []
        while i < len(s):
            # Find the position of the delimiter '#'
            j = i
            while s[j] != '#':
                j += 1
            # The length of the string
            length = int(s[i:j])
            # The actual string starts after the delimiter and has `length` characters
            words.append(s[j + 1:j + 1 + length])
            # Move to the next encoded string
            i = j + 1 + length
        return words