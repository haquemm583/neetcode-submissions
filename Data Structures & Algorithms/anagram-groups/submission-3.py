class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sorted_string = defaultdict(list)
        answer = []
        for string in strs:
            sorted_key = "".join(sorted(string))

            sorted_string[sorted_key].append(string)
        
        return list(sorted_string.values())

        return answer