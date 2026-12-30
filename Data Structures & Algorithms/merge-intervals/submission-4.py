class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        
        if len(intervals) == 1:
            return intervals


        si = sorted(intervals, key=lambda interval: interval[0])

        result = []
        st = si[0][0] 
        pet = si[0][1]
        for i in range(1, len(si)):

            cst = si[i][0]
            cet = si[i][1]
            if cst <= pet:
                pet = max(cet, pet)
            else:
                result.append([st, pet])
                pet = max(cet, pet)
                st = cst

        result.append([st, max(pet, cet)])

        return result
