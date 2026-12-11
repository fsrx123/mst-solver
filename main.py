#!/usr/bin/env python3
"""Minimum spanning tree solver (Kruskal's algorithm).

Reads a graph from /input/<id>.in (or from the path given as the first
command-line argument) and writes the total weight of a minimum spanning
tree to /output/<id>.out (or to the path given as the second argument).

Input format:
    n m
    u v w          (m lines, 0-based endpoints, integer weight)

Output: a single line with the total MST weight, or -1 if the graph is
not connected.  A 1-vertex graph is connected, so its answer is 0.
"""

import sys


def solve(input_path: str, output_path: str) -> None:
    with open(input_path, "rb") as fh:
        data = fh.read()
    nums = list(map(int, data.split()))
    if not nums:
        total = -1
    else:
        n = nums[0]
        m = nums[1]
        edges = []
        idx = 2
        for _ in range(m):
            u = nums[idx]
            v = nums[idx + 1]
            w = nums[idx + 2]
            idx += 3
            if u != v:  # loops can never be part of a tree
                edges.append((w, u, v))
        total = kruskal(n, edges)

    with open(output_path, "w") as fh:
        fh.write(str(total) + "\n")


def kruskal(n: int, edges) -> int:
    """Return the MST total weight, or -1 when the graph is disconnected."""
    if n == 1:
        return 0
    if len(edges) < n - 1:
        return -1  # not enough edges to connect n vertices
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    find_local = find
    for w, u, v in edges:
        ru = find_local(parent, u)
        rv = find_local(parent, v)
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == n - 1:
                break
    return total if taken == n - 1 else -1


def find(parent, x: int) -> int:
    """Iterative find with path compression."""
    root = x
    while parent[root] != root:
        root = parent[root]
    while parent[x] != root:
        parent[x], x = root, parent[x]
    return root


def main() -> None:
    args = sys.argv[1:]
    if len(args) >= 2:
        input_path, output_path = args[0], args[1]
    elif len(args) == 1:
        input_path, output_path = args[0], "/output/out.out"
    else:
        import os

        input_dir = "/input"
        output_dir = "/output"
        # Sort so the single input file is picked deterministically.
        names = sorted(os.listdir(input_dir))
        stem = os.path.splitext(names[0])[0]
        input_path = os.path.join(input_dir, names[0])
        output_path = os.path.join(output_dir, stem + ".out")
    solve(input_path, output_path)


if __name__ == "__main__":
    main()
