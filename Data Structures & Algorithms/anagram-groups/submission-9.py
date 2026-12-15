class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        sorted_strings = {}
        for str in strs:
            sorted_strings["".join(sorted(str))] = []
        
        for str in strs:
            sorted_strings["".join(sorted(str))].append(str)

        return list(sorted_strings.values())
        