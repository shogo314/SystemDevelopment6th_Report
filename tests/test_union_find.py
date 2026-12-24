from cp_library.union_find import UnionFind


def test_initial_state():
    uf = UnionFind(5)
    assert not uf.same(0, 1)
    assert uf.size(0) == 1


def test_merge():
    uf = UnionFind(5)
    uf.merge(0, 1)
    uf.merge(1, 2)

    assert uf.same(0, 2)
    assert not uf.same(0, 3)
    assert uf.size(0) == 3


def test_duplicate_merge():
    uf = UnionFind(5)
    uf.merge(0, 1)
    uf.merge(0, 1)

    assert uf.size(0) == 2
