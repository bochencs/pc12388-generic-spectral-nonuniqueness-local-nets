"""Combinatorial and Pauli word checks for GAUGE and FERMIONS."""
from itertools import combinations, product

def check_strip(length):
    centers = {(i, i) for i in range(1, length + 1)}
    faces = {frozenset((i + a, j + b) for a, b in product((0, 1), repeat=2))
             for x, y in centers for i, j in product((x-1, x), (y-1, y))}
    vertices = set().union(*faces)
    edges = {frozenset((u, v)) for face in faces for u, v in combinations(face, 2)
             if sum(abs(x-y) for x, y in zip(u, v)) == 1}
    memberships = {v: frozenset(face for face in faces if v in face) for v in vertices}
    assert len(set(memberships.values())) == len(vertices)
    assert {v for v in vertices if len(memberships[v]) == 4} == centers
    assert all(len(edge & centers) <= 1 for edge in edges)
    assert len(edges) == 8 * length + 4
    assert len(faces) == 3 * length + 1
    for v in vertices:
        if abs(v[0] - v[1]) == 2 or v == (0, 0):
            assert len(memberships[v]) == 1
            assert all(not edge & centers for edge in edges if v in edge)

def check_complete(size):
    vertices = set(range(size))
    forbidden = ({0, 2}, {1, 3})
    interactions = {frozenset(face) for face in combinations(vertices, 4)
                    if not any(pair <= set(face) for pair in forbidden)}
    interactions.add(frozenset(range(4)))
    assert len({frozenset(face for face in interactions if v in face) for v in vertices}) == size
    edges = list(combinations(vertices, 2))
    assert all(any(set(edge) <= face for face in interactions) for edge in edges)
    for pair in forbidden:
        assert sum(pair <= face for face in interactions) == 1
    # Only cuts containing bd could remove the bd factor from the conjugate.
    for labels in product((0, 1), repeat=size):
        if labels[1] == labels[3]:
            continue
        assert any(labels[i] != labels[j] and (i, j) != (1, 3) and j > 2 for i, j in edges)
    # Rank of generated magnetic words over F_2.
    pivots = {}
    for face in interactions:
        for triangle in combinations(face, 3):
            word = sum(1 << k for k, edge in enumerate(edges) if set(edge) <= set(triangle))
            while word:
                index = word.bit_length()
                if index not in pivots:
                    pivots[index] = word
                    break
                word ^= pivots[index]
    assert len(pivots) == len(edges) - size + 1

def check_fermions(size):
    # A word is a binary subset of the Majoranas.
    for i, j, k in ((0, 1, 2), (size-1, 0, 1)):
        away = [bit for bit in range(2*size) if bit//2 != k]
        pairs = [(1 << a) | (1 << b) for a, b in combinations(away, 2)]
        words = [word for word in range(1 << (2*size))
                 if (word & (3 << (2*i))) == 0 and
                 bin((word & (3 << (2*k)))).count("1") == 1 and
                 all(bin((word & pair)).count("1") != 1 for pair in pairs)]
        assert words == [1 << (2*k), 1 << (2*k+1)]
        product_m = (1 << (2*i)) | (1 << (2*j)) | (3 << (2*k))
        involution = (3 << (2*i)) | (3 << (2*k))
        assert bin((product_m & involution)).count("1") % 2 == 1
        assert ((product_m ^ involution) & (3 << (2*k))) == 0

if __name__ == "__main__":
    for length in range(1, 101):
        check_strip(length)
    for size in range(9, 15):
        check_complete(size)
    for size in range(3, 9):
        check_fermions(size)
    print("Verified 100 strips, K_9 through K_14, Majorana word tests at 3–8 sites.")
