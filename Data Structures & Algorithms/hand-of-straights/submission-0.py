class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
       

        if len(hand) % groupSize != 0: 
            return False

        counts = defaultdict(int)

        for num in hand:
            counts[num] += 1
        

        for num in sorted(counts):
            while counts[num] > 0:
                for i in range(groupSize):
                    if counts[num + i] > 0:
                        counts[num + i] -= 1
                    else:
                        return False
        
        return True
            
