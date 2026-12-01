"""Greedy algorithms: scheduling, knapsack, Huffman coding and intervals."""

import heapq
import itertools


def activity_selection(intervals):
    """Pick the largest set of non-overlapping (start, end) intervals, earliest-finish first."""
    chosen = []
    last_end = float("-inf")
    for start, end in sorted(intervals, key=lambda iv: iv[1]):
        if start >= last_end:
            chosen.append((start, end))
            last_end = end
    return chosen


def fractional_knapsack(items, capacity):
    """Max value for (value, weight) items when fractions may be taken."""
    total = 0.0
    for value, weight in sorted(items, key=lambda it: it[0] / it[1], reverse=True):
        if capacity <= 0:
            break
        take = min(weight, capacity)
        total += value * take / weight
        capacity -= take
    return total


def merge_intervals(intervals):
    """Merge overlapping [start, end] intervals; touching intervals are merged too."""
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


def min_platforms(arrivals, departures):
    """Minimum platforms so no train waits (a platform stays busy through the departure minute)."""
    events = sorted([(t, 1) for t in arrivals] + [(t, -1) for t in departures], key=lambda e: (e[0], -e[1]))
    current = best = 0
    for _, change in events:
        current += change
        best = max(best, current)
    return best


def can_jump(steps):
    """True if the last index is reachable when steps[i] is the max jump from i."""
    reach = 0
    for i, step in enumerate(steps):
        if i > reach:
            return False
        reach = max(reach, i + step)
    return True


def huffman_codes(frequencies):
    """Return {symbol: bitstring} for an optimal prefix code over {symbol: frequency}."""
    if not frequencies:
        return {}
    if len(frequencies) == 1:
        return {next(iter(frequencies)): "0"}
    counter = itertools.count()  # tie-breaker so heap never compares dicts
    heap = [(freq, next(counter), {symbol: ""}) for symbol, freq in frequencies.items()]
    heapq.heapify(heap)
    while len(heap) > 1:
        f1, _, left = heapq.heappop(heap)
        f2, _, right = heapq.heappop(heap)
        merged = {s: "0" + code for s, code in left.items()}
        merged.update({s: "1" + code for s, code in right.items()})
        heapq.heappush(heap, (f1 + f2, next(counter), merged))
    return heap[0][2]
