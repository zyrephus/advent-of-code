waypoint_to_dist = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

def get_program(input_path: str):
    with open(input_path) as file:
        return file.read().strip()

# Part 1
def compute_robot_distance(program: str):
    distance = 0
    last_waypoint = 'r'

    for waypoint in program:
        if last_waypoint == waypoint:
            to_add = 6
        else:
            to_add = (waypoint_to_dist[waypoint] - waypoint_to_dist[last_waypoint] + 6) % 6

        distance += to_add
        last_waypoint = waypoint

    return distance

# Part 2 
def rearrange_program(program: str):
    waypoint_freq = {}
    for waypoint in program:
        waypoint_freq[waypoint] = 1 + waypoint_freq.get(waypoint, 0)

    return "".join(w * waypoint_freq[w] for w in "rvbgyo" if w in waypoint_freq)

program = get_program("input.txt")
print(compute_robot_distance(program))

rearranged_program = rearrange_program(program)
print(compute_robot_distance(rearranged_program))
