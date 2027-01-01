"""Grid Escape Sprint: cheapest path across digit grids.

Bidirectional Dial search. Edge weights are digits 1..9, so every queued
distance lies within [d, d+9] of the distance being settled and a small
circular array of buckets replaces the heap on both sides. The forward
search settles cells by cost from the top-left; the backward search
settles by cost to the bottom-right (stepping backward out of a cell
charges that cell's digit, mirroring the forward step into it). Each
grid is laid out flat with a one-cell border whose distance is pinned
at 0, so neighbour relaxations need no bounds checks and never queue
the border. The searches alternate on whichever frontier is cheaper
and stop once the two frontier distances reach the best meeting cost.
"""

import os

# Map ASCII digits '1'..'9' to their values; everything else to 0.
_TABLE = bytes((i - 48) if 49 <= i <= 57 else 0 for i in range(256))
_INF = 10 ** 9


def solve_grid(rows, r_count, c_count, fwd_buckets, bwd_buckets):
    width = c_count + 2
    size = (r_count + 2) * width
    grid = bytearray(size)
    pos = width + 1
    for row in rows:
        grid[pos:pos + c_count] = row.translate(_TABLE)
        pos += width
    fwd = [_INF] * size
    bwd = [_INF] * size
    for dist in (fwd, bwd):
        dist[:width] = [0] * width
        dist[size - width:] = [0] * width
        edge = width - 1
        while edge < size - 1:
            dist[edge] = 0
            dist[edge + 1] = 0
            edge += width
    for bucket in fwd_buckets:
        del bucket[:]
    for bucket in bwd_buckets:
        del bucket[:]
    fwd_append = [bucket.append for bucket in fwd_buckets]
    bwd_append = [bucket.append for bucket in bwd_buckets]
    start = width + 1
    target = r_count * width + c_count
    if start == target:
        return 0
    fwd[start] = 0
    fwd_append[0](start)
    bwd[target] = 0
    bwd_append[0](target)
    best = _INF
    f_level = 0
    b_level = 0
    while True:
        while not fwd_buckets[f_level & 127]:
            f_level += 1
        while not bwd_buckets[b_level & 127]:
            b_level += 1
        if f_level + b_level >= best:
            return best
        if f_level <= b_level:
            bucket = fwd_buckets[f_level & 127]
            d = f_level
            for idx in bucket:
                if fwd[idx] != d:
                    continue
                meet = d + bwd[idx]
                if meet < best:
                    best = meet
                n = idx - 1
                nd = d + grid[n]
                if nd < fwd[n]:
                    fwd[n] = nd
                    fwd_append[nd & 127](n)
                n = idx + 1
                nd = d + grid[n]
                if nd < fwd[n]:
                    fwd[n] = nd
                    fwd_append[nd & 127](n)
                n = idx - width
                nd = d + grid[n]
                if nd < fwd[n]:
                    fwd[n] = nd
                    fwd_append[nd & 127](n)
                n = idx + width
                nd = d + grid[n]
                if nd < fwd[n]:
                    fwd[n] = nd
                    fwd_append[nd & 127](n)
            del bucket[:]
            f_level += 1
        else:
            bucket = bwd_buckets[b_level & 127]
            d = b_level
            for idx in bucket:
                if bwd[idx] != d:
                    continue
                meet = d + fwd[idx]
                if meet < best:
                    best = meet
                nd = d + grid[idx]
                n = idx - 1
                if nd < bwd[n]:
                    bwd[n] = nd
                    bwd_append[nd & 127](n)
                n = idx + 1
                if nd < bwd[n]:
                    bwd[n] = nd
                    bwd_append[nd & 127](n)
                n = idx - width
                if nd < bwd[n]:
                    bwd[n] = nd
                    bwd_append[nd & 127](n)
                n = idx + width
                if nd < bwd[n]:
                    bwd[n] = nd
                    bwd_append[nd & 127](n)
            del bucket[:]
            b_level += 1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    with open(os.path.join(in_dir, name), "rb") as fh:
        tokens = fh.read().split()
    total = int(tokens[0])
    fwd_buckets = [[] for _ in range(128)]
    bwd_buckets = [[] for _ in range(128)]
    answers = []
    p = 1
    for _ in range(total):
        r_count = int(tokens[p])
        c_count = int(tokens[p + 1])
        p += 2
        rows = tokens[p:p + r_count]
        p += r_count
        answers.append(
            str(solve_grid(rows, r_count, c_count, fwd_buckets, bwd_buckets))
        )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
