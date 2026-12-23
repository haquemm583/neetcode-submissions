class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        def distance_from_origin(x, y):
            return math.sqrt((x * x) + (y * y))
        
        distances = []

        for i in range(len(points)):
            distance = distance_from_origin(points[i][0], points[i][1])
            distances.append((points[i], distance))

        distances = sorted(distances, key = lambda distance: distance[1])

        return [point[0] for point in distances[:k]]
        


