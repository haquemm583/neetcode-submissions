class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for str in strs:
            encoded_string = encoded_string + f"{len(str)}#{str}"
        return encoded_string
        
    def decode(self, s: str) -> List[str]:
        words = []
        i = 0

        while i < len(s):
            j = i

            while s[j] != "#":
                j += 1
            
            length = int(s[i:j])

            word = s[j + 1: j+ 1 + length]

            words.append(word)

            i = j + 1 + length

        return words


