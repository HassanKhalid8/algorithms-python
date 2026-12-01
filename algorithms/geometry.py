"""Computational geometry on 2D points given as (x, y) tuples."""

import math


def cross(o, a, b):
    """Z-component of (a - o) x (b - o): > 0 left turn, < 0 right turn, 0 collinear."""
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def _on_segment(p, q, r):
    """True if collinear point q lies within the bounding box of segment pr."""
    return min(p[0], r[0]) <= q[0] <= max(p[0], r[0]) and min(p[1], r[1]) <= q[1] <= max(p[1], r[1])


def segments_intersect(p1, p2, q1, q2):
    """True if closed segments p1p2 and q1q2 share at least one point."""
    d1, d2 = cross(q1, q2, p1), cross(q1, q2, p2)
    d3, d4 = cross(p1, p2, q1), cross(p1, p2, q2)
    if ((d1 > 0) != (d2 > 0)) and d1 and d2 and ((d3 > 0) != (d4 > 0)) and d3 and d4:
        return True
    return (
        (d1 == 0 and _on_segment(q1, p1, q2))
        or (d2 == 0 and _on_segment(q1, p2, q2))
        or (d3 == 0 and _on_segment(p1, q1, p2))
        or (d4 == 0 and _on_segment(p1, q2, p2))
    )


def convex_hull(points):
    """Andrew's monotone chain. Returns hull vertices counter-clockwise, no collinear points."""
    pts = sorted(set(points))
    if len(pts) <= 2:
        return pts

    def half(sequence):
        chain = []
        for p in sequence:
            while len(chain) >= 2 and cross(chain[-2], chain[-1], p) <= 0:
                chain.pop()
            chain.append(p)
        return chain

    lower, upper = half(pts), half(reversed(pts))
    return lower[:-1] + upper[:-1]


def polygon_area(vertices):
    """Signed area by the shoelace formula (positive when counter-clockwise)."""
    n = len(vertices)
    twice = sum(vertices[i][0] * vertices[(i + 1) % n][1] - vertices[(i + 1) % n][0] * vertices[i][1] for i in range(n))
    return twice / 2


def point_in_polygon(point, vertices):
    """Ray casting. Points on an edge count as inside."""
    x, y = point
    n = len(vertices)
    inside = False
    for i in range(n):
        a, b = vertices[i], vertices[(i + 1) % n]
        if cross(a, b, point) == 0 and _on_segment(a, point, b):
            return True
        if (a[1] > y) != (b[1] > y):
            x_cross = a[0] + (y - a[1]) * (b[0] - a[0]) / (b[1] - a[1])
            if x < x_cross:
                inside = not inside
    return inside


def closest_pair(points):
    """Smallest distance between two of the points. O(n log n) divide and conquer."""
    if len(points) < 2:
        raise ValueError("need at least two points")
    by_x = sorted(points)

    def solve(pts):
        if len(pts) <= 3:
            best = min(math.dist(a, b) for i, a in enumerate(pts) for b in pts[i + 1:])
            return best, sorted(pts, key=lambda p: p[1])
        mid = len(pts) // 2
        mid_x = pts[mid][0]
        d_left, left = solve(pts[:mid])
        d_right, right = solve(pts[mid:])
        best = min(d_left, d_right)
        merged, i, j = [], 0, 0  # merge by y so the strip scan stays linear
        while i < len(left) or j < len(right):
            if j == len(right) or (i < len(left) and left[i][1] <= right[j][1]):
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1
        strip = [p for p in merged if abs(p[0] - mid_x) < best]
        for k, p in enumerate(strip):
            for q in strip[k + 1:k + 8]:
                if q[1] - p[1] >= best:
                    break
                best = min(best, math.dist(p, q))
        return best, merged

    return solve(by_x)[0]
