class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        
        int_string = "".join(str(num) for num in digits)

        val_increment = int(int_string) + 1

        new_string = str(val_increment)

        res = []

        for i in range(len(new_string)):
            res.append(int(new_string[i]))
        return res
