class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        cars = [(position[i], speed[i]) for i in range(len(position))]
        fleets = 0
        time = 0

        for pos, speed in sorted(cars, reverse=True):

            dest_time = (target-pos)/speed

            if time < dest_time:
                fleets +=1 
                time = dest_time

        return fleets
        