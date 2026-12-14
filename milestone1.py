import json
import math
import sys

SQRT3 = math.sqrt(3.0)
EPS = 1e-9

def get_hex_corners(cx, cy, a):
    h = (SQRT3 / 2.0) * a
    return [
        (cx + a, cy),
        (cx + 0.5 * a, cy + h),
        (cx - 0.5 * a, cy + h),
        (cx - a, cy),
        (cx - 0.5 * a, cy - h),
        (cx + 0.5 * a, cy - h),
    ]

# Check if a single point (px, py) is inside the hexagon 
def is_point_inside(px, py, cx, cy, a):
    dx = abs(px - cx)
    dy = abs(py - cy)
    h = (SQRT3 / 2.0) * a
    if dx > a + EPS or dy > h + EPS:
        return False
    if SQRT3 * dx + dy > SQRT3 * a + EPS:
        return False
    return True

# Check if a hexagon touches a rectangle
def hex_touches_rect(cx, cy, a, x, y, w, h):
    x2, y2 = x + w, y + h
    hh = (SQRT3 / 2.0) * a

    if cx + a <= x + EPS or cx - a >= x2 - EPS or cy + hh <= y + EPS or cy - hh >= y2 - EPS:
        return False

    if x <= cx <= x2 and y <= cy <= y2:
        return True

    for px, py in ((x, y), (x2, y), (x2, y2), (x, y2)):
        if is_point_inside(px, py, cx, cy, a):
            return True

    for hx, hy in get_hex_corners(cx, cy, a):
        if x <= hx <= x2 and y <= hy <= y2:
            return True

    if (x <= cx <= x2) or (y <= cy <= y2):
        return True

    return False

# Check if 1 rectangle fits completely inside 1 hexagon
def rect_fits_in_one_hex(x, y, w, h, a):
    cx = x + 0.5 * w
    cy = y + 0.5 * h
    for px, py in ((x, y), (x + w, y), (x + w, y + h), (x, y + h)):
        if not is_point_inside(px, py, cx, cy, a):
            return False
    return True

#Solve one test case
def solve_case(case):
    a = float(case["side"])
    dx = 1.5 * a
    dy = SQRT3 * a
    hh = 0.5 * dy

    chosen_centers = set()

    for x, y, w, h in case["care_areas"]:
        if rect_fits_in_one_hex(x, y, w, h, a):
            cx = round(x + 0.5 * w, 6)
            cy = round(y + 0.5 * h, 6)
            chosen_centers.add((cx, cy))
            continue
        start_x = x + 0.5 * a
        start_y = y + hh

        col = 0
        while True:
            cx = start_x + col * dx
            if cx - a >= x + w - EPS:
                break

            y_shift = hh if (col % 2 != 0) else 0.0
            row = -1 if (col % 2 != 0) else 0

            while True:
                cy = start_y + row * dy + y_shift
                if cy - hh >= y + h - EPS:
                    break
                if hex_touches_rect(cx, cy, a, x, y, w, h):
                    chosen_centers.add((round(cx, 6), round(cy, 6)))
                row += 1
            col += 1

    return [[cx, cy] for cx, cy in chosen_centers]

def main():
    input_file = sys.argv[1] if len(sys.argv) > 1 else "input.json"
    output_file = sys.argv[2] if len(sys.argv) > 2 else "output.json"

    with open(input_file, "r", encoding="utf-8") as f:
        cases = json.load(f)

    results = []
    for idx, case in enumerate(cases):
        shots = solve_case(case)
        results.append(shots)
        print(f"Case {idx + 1}: {len(case['care_areas'])} care areas -> {len(shots)} hexagons")

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print(f"{output_file}")

if __name__ == "__main__":
    main()
