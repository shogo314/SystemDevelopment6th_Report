class FenwickTree:
    def __init__(self, n: int):
        self.n = n
        self.data = [0] * n

    def add(self, p: int, x: int) -> None:
        while p < self.n:
            self.data[p] += x
            p |= p + 1

    def prefix_sum(self, r: int) -> int:
        result = 0
        while r > 0:
            result += self.data[r - 1]
            r &= r - 1
        return result

    def sum(self, left: int, right: int) -> int:
        return self.prefix_sum(right) - self.prefix_sum(left)
