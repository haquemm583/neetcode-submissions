class Solution:
    def hammingWeight(self, n: int) -> int:
        bn = bin(n)
        res = 0
        for c in bn:
            if c == "1":
                res +=1

        return res
