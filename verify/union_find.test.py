# verification-helper: PROBLEM https://judge.yosupo.jp/problem/unionfind

import sys

from cp_library.union_find import UnionFind

input = sys.stdin.buffer.readline

n, q = map(int, input().split())
uf = UnionFind(n)
ans = []

for _ in range(q):
    t, u, v = map(int, input().split())

    if t == 0:
        uf.merge(u, v)
    else:
        ans.append(str(int(uf.same(u, v))))

print("\n".join(ans))
