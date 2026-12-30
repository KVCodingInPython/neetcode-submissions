class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        if len(position) == 1:
            return 1

        fleet_num = 0
        stack = []
        cars = []
        n = len(position)

        for i in range(n):
            cars.append((position[i], speed[i]))
        
        cars.sort(reverse = True)

        
        for i in range(n):  # Loop through 'cars'
            cur_position = cars[i][0]
            cur_speed = cars[i][1]
            cur_arrival_time = (target - cur_position) / cur_speed
            if not stack or cur_arrival_time > stack[-1]:
                fleet_num += 1
                stack.append(cur_arrival_time)
                
                # Previous 'fleet''s arrival time
            
       
       

        return fleet_num

        





            
        