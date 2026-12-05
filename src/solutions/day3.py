import sys

input = sys.stdin.read() if not sys.stdin.isatty() else ""
if not input: exit("No input")

part_1, part_2 = 0, 0

trees = [(x, y) for y, r in enumerate(input.splitlines()) for x, c in enumerate(r) if c == "#"]
lookup = set(trees)

for x, y in trees:
    for nx, ny in trees:
        if nx >= x or ny > y: continue
        if nx >= x and ny >= y: break

        dx, dy = x - nx, y - ny

        if (nx+dy,ny-dx) in lookup and (x+dy,y-dx) in lookup:
            part_1 += 1 if dy == 0 else 0
            part_2 += 1

print(f"Part 1: {part_1}\nPart 2: {part_2}")
