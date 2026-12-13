#!/usr/bin/env python3
"""Replace a 地图 render's hand-drawn roads with clean ones: straight, one width,
square gaps around every label. Illustrations, title and letters stay untouched.
usage: redraw_roads.py in.png config.json out.png   (config format: references/roads-example.json)"""
import sys, json, math
from collections import deque
from PIL import Image

src = Image.open(sys.argv[1]).convert("RGB"); sp = src.load(); W, H = src.size
cfg = json.load(open(sys.argv[2]))
out = src.copy(); op = out.load()
cr, bs = cfg["road_test"], cfg["base_test"]
def cream(p): return p[0] > cr[0] and p[1] > cr[1] and p[2] > cr[2]
def base(p):  return bs[0][0] < p[0] < bs[0][1] and bs[1][0] < p[1] < bs[1][1] and bs[2][0] < p[2] < bs[2][1]
EXCL = cfg["keep_boxes"]          # illustrations and title: never touched
def excl(x, y): return any(a <= x < c and b <= y < d for a, b, c, d in EXCL)

# 1. cream components outside the kept boxes: big ones are roads, small ones are letters and dots
seen = bytearray(W * H); roads, letters, comps = [], [], []
for y in range(H):
    for x in range(W):
        if seen[y * W + x] or excl(x, y) or not cream(sp[x, y]): continue
        q = deque([(x, y)]); seen[y * W + x] = 1; pts = []
        while q:
            a, b = q.popleft(); pts.append((a, b))
            for u, v in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                if 0 <= u < W and 0 <= v < H and not seen[v * W + u] and not excl(u, v) and cream(sp[u, v]):
                    seen[v * W + u] = 1; q.append((u, v))
        comps.append(pts)
big = [c for c in comps if len(c) >= cfg.get("min_road_area", 900)]
roadset = {p for c in big for p in c}
for c in comps:
    if len(c) >= cfg.get("min_road_area", 900): roads.extend(c)
    # a small piece within 3 px of a road is a broken-off bit of road, not a letter
    elif any((x + dx, y + dy) in roadset for x, y in c for dx in (-3, 0, 3) for dy in (-3, 0, 3)): roads.extend(c)
    else: letters.extend(c)
roadtex = [sp[x, y] for x, y in roads[::7]]
letterset = set(letters)

# 2. erase the drawn roads (plus a 2 px halo) with the nearest plain background pixel
er = {(x + dx, y + dy) for x, y in roads for dx in range(-2, 3) for dy in range(-2, 3)
      if 0 <= x + dx < W and 0 <= y + dy < H and not excl(x + dx, y + dy)}
for x, y in er:
    if (x, y) in letterset: continue
    for d in range(3, 60):
        hit = next((sp[u, v] for u, v in ((x + d, y), (x - d, y), (x, y + d), (x, y - d))
                    if 0 <= u < W and 0 <= v < H and (u, v) not in er and base(sp[u, v])), None)
        if hit: op[x, y] = hit; break

# 3. draw the new roads
HALF = cfg["road_width"] / 2; GAP = cfg.get("label_gap", 13)
R = {}
for name, (p0, p1) in cfg["roads"].items():
    L = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
    R[name] = (p0[0], p0[1], (p1[0] - p0[0]) / L, (p1[1] - p0[1]) / L, L)
def tf(name, x, y):
    x0, y0, ux, uy, L = R[name]
    return (x - x0) * ux + (y - y0) * uy, abs(-(x - x0) * uy + (y - y0) * ux), L
gaps = {k: [] for k in R}
for name, lab in cfg["labels"].items():
    a, b, c, d = lab["box"]
    ts = [tf(lab["road"], x, y)[0] for x, y in letters if a <= x < c and b <= y < d]
    if not ts: print("no letters found for", name); continue
    gaps[lab["road"]].append((min(ts) - GAP, max(ts) + GAP))
def ingap(k, t): return any(g0 <= t <= g1 for g0, g1 in gaps[k])
def inroad(x, y):
    hits = [(k, t) for k in R for t, s, L in [tf(k, x, y)] if 0 <= t <= L and s <= HALF]
    # a road crossing another road's label gap stays cut, so labels are never crossed
    if any(ingap(k, t) for k, t in hits): return False
    return bool(hits)
for y in range(H):
    for x in range(W):
        p = op[x, y]
        if not base(p) or (x, y) in letterset: continue
        cov = sum(inroad(x + dx, y + dy) for dx in (0.25, 0.75) for dy in (0.25, 0.75)) / 4
        if cov:
            r = roadtex[(x * 73856093 ^ y * 19349663) % len(roadtex)]
            op[x, y] = tuple(round(r[i] * cov + p[i] * (1 - cov)) for i in range(3))

# 4. things standing in front of a road (a chimney, a tree): copy them back from just below the road
for o in cfg.get("in_front", []):
    a, b, c, d = o["box"]; dy = o["copy_from_dy"]; core = o.get("core_x", [a, a - 1])
    for y in range(b, d):
        for x in range(a, c):
            if core[0] <= x <= core[1] or not base(sp[x, y + dy]): op[x, y] = sp[x, y + dy]
out.save(sys.argv[3]); print("saved", sys.argv[3])
