import sys

input = sys.stdin.read() if not sys.stdin.isatty() else ""
if not input: exit("No input")

import math, numpy as np
import cv2, imageio.v2 as imageio
from collections import Counter

print("Processing... ", end='', flush=True)

ids_list = [int(line) for line in input.splitlines() if line.strip()]
ids_counts = Counter(ids_list)

vis_size     = 512
vis_fps      = 30
vis_dur      = 15.0
vis_anim_dur = round(vis_fps * (vis_dur - 2.5))
vis_fin_dur  = round(vis_fps * 2.5)
vis_grid     = math.ceil(math.sqrt(max(ids_counts) + 1))
vis_cell     = vis_size / vis_grid
vis_max      = max(ids_counts.values())

vis_writer = imageio.get_writer("vis/day1.webp", duration=1000 / vis_fps, loop=0)
vis_count    = np.zeros((vis_grid, vis_grid), dtype=np.float32)
vis_flash    = np.zeros((vis_grid, vis_grid), dtype=np.float32)

def render():
    t = np.clip(vis_count / max(1, vis_max), 0.0, 1.0)
    rgb = np.stack([
        np.where(vis_count > 0, np.round(191 * np.clip(1.5 - np.abs(4.0 * t - o), 0, 1)) + 64, 0)
        for o in (3.0, 2.0, 1.0)
    ], axis=-1).astype(np.float32)

    f_3d = vis_flash[..., None]
    base = np.clip(rgb * (1.0 - f_3d) + 255.0 * f_3d, 0, 255).astype(np.uint8)
    canvas = cv2.resize(base, (vis_size, vis_size), interpolation=cv2.INTER_NEAREST)

    return canvas

prev = 0
for next in np.linspace(1, len(ids_list), vis_anim_dur, dtype=int):
    for k in ids_list[prev:next]:
        vis_count[divmod(k, vis_grid)] += 1
        vis_flash[divmod(k, vis_grid)] = 1.0

    prev = next

    vis_writer.append_data(render())
    vis_flash *= 0.82

for h in range(vis_fin_dur):
    frame = render()

    ordered = ids_counts.most_common()
    top, bot = [k for k, _ in ordered[:3]], [k for k, _ in ordered[-3:]]
    half = max(3, int(math.ceil(vis_cell * 0.5)) + 1)

    for keys, color in ((top, (255,64,64)), (bot, (64,64,255))):
        for k in keys:
            cx = int(round(((k % vis_grid) + 0.5) * vis_cell))
            cy = int(round(((k // vis_grid) + 0.5) * vis_cell))
            cv2.rectangle(frame, (cx - half, cy - half), (cx + half, cy + half), color, cv2.FILLED, cv2.LINE_4)

    vis_writer.append_data(frame)
    vis_flash *= 0.75

vis_writer.close()

print("done!")
