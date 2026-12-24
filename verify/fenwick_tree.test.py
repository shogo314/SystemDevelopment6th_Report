# verification-helper: PROBLEM https://judge.yosupo.jp/problem/point_add_range_sum

import sys

from cp_library.fenwick_tree import FenwickTree

input = sys.stdin.buffer.readline

n, q = map(int, input().split())
a = list(map(int, input().split()))
fw = FenwickTree(n)

for i, x in enumerate(a):
    fw.add(i, x)

ans = []

for _ in range(q):
    t, x, y = map(int, input().split())

    if t == 0:
        fw.add(x, y)
    else:
        ans.append(str(fw.sum(x, y)))

print("\n".join(ans))
