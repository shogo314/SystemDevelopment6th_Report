class UnionFind:
    def __init__(self, n: int):
        self.parent = [-1] * n

    def leader(self, a: int) -> int:
        if self.parent[a] < 0:
            return a
        self.parent[a] = self.leader(self.parent[a])
        return self.parent[a]

    def merge(self, a: int, b: int) -> int:
        a = self.leader(a)
        b = self.leader(b)

        if a == b:
            return a

        if self.parent[a] > self.parent[b]:
            a, b = b, a

        self.parent[a] += self.parent[b]
        self.parent[b] = a
        return a

    def same(self, a: int, b: int) -> bool:
        return self.leader(a) == self.leader(b)

    def size(self, a: int) -> int:
        return -self.parent[self.leader(a)]
