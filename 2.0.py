#All existing waypoints

waypoints = "roygbv" * 2000
position= 0



with open("Assets/2.0 Program Robot") as file:
    wanted = file.read().strip()

for instruction in wanted:
        next_position =waypoints.find(instruction, position + 1)
        print(next_position)
        position = next_position
print(position)