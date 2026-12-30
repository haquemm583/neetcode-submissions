class Solution:
    def countBits(self, n: int) -> List[int]:
        
        res = []
        for i in range(n + 1):

            bn = bin(i)
            res.append(bn.count("1"))

        return res