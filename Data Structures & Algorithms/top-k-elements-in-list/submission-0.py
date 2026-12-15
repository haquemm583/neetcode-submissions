class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)
        for num in nums:
            count[num] = count[num] + 1
        
        sorted_items = sorted(count.items(), key=lambda item: item[1], reverse=True)
        results = []

        for i in range(k):
            results.append(sorted_items[i][0])

        return results
        
        

