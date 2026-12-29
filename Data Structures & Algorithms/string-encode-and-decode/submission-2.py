class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""
        for word in strs:
            lengthOfString = len(word)
            # Use 4 digits for the length
            encoded_str += f"{lengthOfString:04d}{word}"
        return encoded_str

    def decode(self, s: str) -> List[str]:
        i = 0
        words = []
        while i < len(s):
            # Read the fixed-length prefix (4 digits)
            length = int(s[i:i + 4])
            # The actual string starts after the 4 digits and has `length` characters
            words.append(s[i + 4:i + 4 + length])
            # Move to the next encoded string
            i = i + 4 + length
        return words