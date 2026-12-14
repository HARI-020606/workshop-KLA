import math
def point_in_hex(px, py, cx, cy, a):
    dx = abs(px - cx)
    dy = abs(py - cy)
    h = math.sqrt(3) * a / 2
    if dx > a or dy > h:
        return False
    return (h - dy) * (a / 2) >= (dx - a / 2) * h if dx > a / 2 else True
def segments_intersect(p1, p2, p3, p4):
    def ccw(A, B, C):
        return (C[1] - A[1]) * (B[0] - A[0]) > (B[1] - A[1]) * (C[0] - A[0])
    return ccw(p1, p3, p4) != ccw(p2, p3, p4) and ccw(p1, p2, p3) != ccw(p1, p2, p4)
def hex_intersects_rect(cx, cy, a, rx, ry, rw, rh):
    h = math.sqrt(3) * a / 2
    if cx + a <= rx or cx - a >= rx + rw or cy + h <= ry or cy - h >= ry + rh:
        return False

    hex_verts = [
        (cx - a / 2, cy - h), (cx + a / 2, cy - h),
        (cx + a, cy), (cx + a / 2, cy + h),
        (cx - a / 2, cy + h), (cx - a, cy)
    ]
    rect_verts = [
        (rx, ry), (rx + rw, ry), (rx + rw, ry + rh), (rx, ry + rh)
    ]

    for vx, vy in rect_verts:
        if point_in_hex(vx, vy, cx, cy, a):
            return True

    for vx, vy in hex_verts:
        if rx <= vx <= rx + rw and ry <= vy <= ry + rh:
            return True

    for i in range(6):
        h1, h2 = hex_verts[i], hex_verts[(i + 1) % 6]
        for j in range(4):
            r1, r2 = rect_verts[j], rect_verts[(j + 1) % 4]
            if segments_intersect(h1, h2, r1, r2):
                return True

    return False

def calc(a, areas):
    if not areas:
        return 0, []

    hex_h = math.sqrt(3) * a
    step_x = 1.5 * a
    step_y = hex_h

    min_x = min(r[0] for r in areas)
    min_y = min(r[1] for r in areas)
    max_x = max(r[0] + r[2] for r in areas)
    max_y = max(r[1] + r[3] for r in areas)

    cols = math.ceil((max_x - min_x + 0.5 * a) / step_x) + 1
    rows = math.ceil((max_y - min_y + 0.5 * hex_h) / step_y) + 1

    hexagons = []

    for col in range(-1, cols):
        hx = min_x + col * step_x
        y_offset = -(hex_h / 2) if col % 2 != 0 else 0

        for row in range(rows):
            hy = min_y + y_offset + row * step_y
            cx = hx + a
            cy = hy + hex_h / 2

            for rx, ry, rw, rh in areas:
                if hex_intersects_rect(cx, cy, a, rx, ry, rw, rh):
                    hexagons.append((round(hx, 4), round(hy, 4)))
                    break

    return len(hexagons), hexagons
def center(hexagons):
  li=[]
  for x,y in hexagons:
    li.append([x+a,y+(math.sqrt(3)/2)*a])
  return li

a = float(input(""))
n = int(input(""))

care_areas = []
for i in range(n):
    x, y, w, h = map(float, input(f" {i + 1}: ").split())
    care_areas.append([x, y, w, h])

count, coords = calc(a, care_areas)
print("Total hexagons:", count)
print("Hexagon lower-left points:", coords)
c=center(coords)
for i in c:
  result = [[round(num, 6) for num in row] for row in c]
print(result)