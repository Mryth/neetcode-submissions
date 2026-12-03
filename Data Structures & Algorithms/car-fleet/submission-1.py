class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position,speed),reverse = True)
        fleets = 0
        current_t = 0.0
        for p,s in cars:
            t = (target - p)/s
            if t > current_t:
                current_t = t
                fleets += 1
        return fleets