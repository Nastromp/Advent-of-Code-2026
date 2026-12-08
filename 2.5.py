#All existing waypoints

waypoints = "roygbv" * 2000
position= 0
best_color =""
best_distance = 0

with open("Assets/2.0 Program Robot") as file:
    wanted = file.read().strip()

while wanted:
    best_color = ""
    best_distance = 0

    for color in wanted:
        distance = waypoints.find(color, position + 1) - position
        if distance > best_distance:
            best_distance = distance
            best_color = color

    wanted = wanted.replace(best_color, "", 1)
    position = position + best_distance
    print(best_color, best_distance)   # check, not part of the solution

print(position)