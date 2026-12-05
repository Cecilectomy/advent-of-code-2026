import sys

input = sys.stdin.read() if not sys.stdin.isatty() else ""
if not input: exit("No input")

import math
from collections import Counter

ids = Counter(int(line) for line in input.splitlines() if line.strip())
part_1 = math.prod([k for k, _ in ids.most_common(3)]) if ids else 0
part_2 = math.prod([k for k, _ in ids.most_common()][-3:]) if ids else 0

print(f"Part 1: {part_1}\nPart 2: {part_2}")
