class Solution:

    def encode(self, strs: List[str]) -> str:
        return "".join([f"{len(str)}#{str}" for str in strs])

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0

        while(i < len(s)):
            j = i
            while s[j] != "#":
                j += 1
            
            length = int(s[i:j])

            str_begin = j + 1
            str_end = str_begin + length

            i = str_end

            str = s[str_begin:str_end]
            result.append(str)
        return result