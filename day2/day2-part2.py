from collections import Counter

colors = "roygbv"
cycle_length = len(colors)

program = ""
with open("input.txt", "r") as f:
    program = "".join(sorted(f.read().rstrip()))

counts = Counter(program)

program = ""
for color in "rvbgyo":
    program += color * counts[color]

current_color = "r"

total_distance = 0

for next_color in program:
    current_pos = colors.find(current_color)
    next_pos = colors.find(next_color)
    distance = next_pos - current_pos

    if distance <= 0:
        total_distance += cycle_length - abs(distance)
    else:
        total_distance += distance
    current_color = next_color

print(total_distance)
