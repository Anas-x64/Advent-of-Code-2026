with open('input.txt') as f:
    grid = f.read().splitlines()

trees = []
for r in range(len(grid)):
    for c in range(len(grid[r])):
        if grid[r][c] == "#":
            trees.append((r, c))

tree_set = set(trees)

count = 0
for p in trees:
    for q in trees:
        if p == q:
            continue
        dr = q[0] - p[0]
        dc = q[1] - p[1]
        wr = -dc
        wc = dr
        p2 = (p[0] + wr, p[1] + wc)
        q2 = (q[0] + wr, q[1] + wc)
        if p2 in tree_set and q2 in tree_set:
            count += 1

print(count // 4)
