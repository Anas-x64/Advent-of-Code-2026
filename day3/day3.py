with open('input.txt') as f:
    grid = f.read().splitlines()

count = 0
for r in range (len(grid)):
    for c in range (len(grid[r])):
        if grid[r][c] =="#":
            for s in range(1, len(grid)):
                if r + s >= len(grid) or c + s >= len(grid[r]):
                    break
                if grid[r][c + s] == "#" and grid[r + s][c] == "#" and grid[r + s][c + s] == "#":
                    count += 1

        else:
            print(".")
print(count)
