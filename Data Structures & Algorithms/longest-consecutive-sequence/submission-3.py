class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        nums_set = set(nums)
        largest = 1
        starts = []
        for num in nums:
            if num - 1 in nums_set:
                continue
            starts.append(num)

        for num in starts:
            current_start = num
            count = 1
            while current_start + 1 in nums_set:
                count +=1
                current_start +=1
            largest = max(count, largest)
        return largest

