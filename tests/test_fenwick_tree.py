from cp_library.fenwick_tree import FenwickTree


def test_initial_state():
    fw = FenwickTree(5)
    assert fw.sum(0, 5) == 0


def test_add_and_sum():
    fw = FenwickTree(5)
    fw.add(0, 3)
    fw.add(2, 5)
    fw.add(4, 7)

    assert fw.sum(0, 5) == 15
    assert fw.sum(1, 4) == 5
    assert fw.sum(2, 2) == 0


def test_negative_update():
    fw = FenwickTree(5)
    fw.add(2, 10)
    fw.add(2, -4)

    assert fw.sum(2, 3) == 6
