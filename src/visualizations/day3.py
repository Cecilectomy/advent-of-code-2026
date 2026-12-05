import sys

input = sys.stdin.read() if not sys.stdin.isatty() else ""
if not input: exit("No input")

import cv2, colorsys, math
import imageio.v2 as imageio
import numpy as np

print("Processing... ", end='', flush=True)

vis_data=[]

lines = input.splitlines()
trees = [(x, y) for y, r in enumerate(lines) for x, c in enumerate(r) if c == '#']
lookup = set(trees)

for x, y in trees:
    for nx, ny in trees:
        if nx >= x or ny > y: continue
        if nx >= x and ny >= y: break

        dx, dy = x - nx, y - ny

        if (nx+dy,ny-dx) in lookup and (x+dy,y-dx) in lookup:
            vis_data.append([(x,y), (nx,ny), (nx+dy,ny-dx), (x+dy,y-dx)])

vis_size   = 512
vis_fps    = 30
vis_dur    = 15.0
vis_fade   = 100
vis_frames = int(len(vis_data) + vis_fade) + (vis_fps - (int(len(vis_data) + vis_fade) % vis_fps)) % vis_fps
vis_scale  = vis_size / len(lines)

vis_writer = imageio.get_writer("vis/day3.webp", duration=1000 / vis_fps, loop=0)
vis_frame  = np.zeros((vis_size, vis_size, 3), dtype=np.uint8)
vis_data   = [np.round(np.array(p, dtype=float) * vis_scale).astype(np.int32) for p in vis_data]

for s in np.linspace(0, vis_frames - 1, round(vis_fps * vis_dur)):
    i = round(s)
    vis_frame.fill(0)
    for j in range(0, min(i, len(vis_data))):
        cv2.polylines(
            vis_frame,
            [np.array(np.array(vis_data[j], dtype=float), dtype=np.int32)],
            isClosed=True,
            color=tuple(int(c * 255) for c in colorsys.hsv_to_rgb((j * 0.010) % 1.0, 0.85, 0.25 + 0.75 * (1.0 - min(1.0, max(0, i - j) / vis_fade)))),
            thickness=1, lineType=cv2.LINE_AA
        )

    vis_writer.append_data(vis_frame)

vis_writer.close()

print("done!")
