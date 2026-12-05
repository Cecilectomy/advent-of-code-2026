import sys

input = sys.stdin.read() if not sys.stdin.isatty() else ""
if not input: exit("No input")

def execute(instructions):
    map = {c:i+1 for i, c in enumerate("roygbv")}
    current = 1
    steps = 0

    for i in instructions:
        steps += (map[i] + (0 if map[i] > current else 6)) - current
        current = map[i]

    return steps

part_1 = execute(input)
part_2 = execute("".join(sorted(input, key={c:i for i, c in enumerate("rvbgyo")}.get)))

print(f"Part 1: {part_1}\nPart 2: {part_2}")
