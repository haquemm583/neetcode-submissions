class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        answer = defaultdict(list)
        for string in strs:
            sortedString = "".join(sorted(string))
            answer[sortedString].append(string)
        return list(answer.values())


        