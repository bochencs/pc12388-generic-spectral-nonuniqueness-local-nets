"""Finite checks for the induced-link gauge examples and the fermion invariant."""

from itertools import combinations, product


def check_independence(vertices, edges, constraints):
    # Coordinates of Pauli X words in the common edge basis.
    # Count all cuts on each support directly, including all products of stars.
    n = len(vertices)
    labels = {v: i for i, v in enumerate(vertices)}
    links = [(1 << labels[a]) | (1 << labels[b]) for a, b in edges]
    stars = {
        v: sum(1 << i for i, edge in enumerate(links) if edge & (1 << labels[v]))
        for v in constraints
    }
    cuts = {0}
    for star in stars.values():
        cuts |= {c ^ star for c in cuts}

    inside = {
        region: sum(1 << i for i, edge in enumerate(links) if edge & ~region == 0)
        for region in range(1 << n)
    }
    multiplicity = {}
    for left in range(1 << n):
        unassigned = (1 << n) - 1 - left
        right = unassigned
        while True:
            x, y = inside[left], inside[right]
            for mask in (x, y, x | y):
                if mask not in multiplicity:
                    multiplicity[mask] = sum(1 for c in cuts if c & ~mask == 0)
            assert multiplicity[x | y] == multiplicity[x] * multiplicity[y]
            if right == 0:
                break
            right = (right - 1) & unassigned
    print(f"{n} vertices, {len(edges)} links, {len(cuts)} cuts, "
          f"{3**n} ordered disjoint pairs")


def check_rectangles():
    for m, n in product(range(3, 12), repeat=2):
        vertices = set(product(range(m), range(n)))
        squares = [
            set(product((i, i + 1), (j, j + 1)))
            for i, j in product(range(m - 1), range(n - 1))
        ]
        edges = {tuple(sorted(e)) for s in squares for e in combinations(s, 2)}
        assert len(edges) == m*n - 1 + 3*len(squares)
        assert 512*len(squares) < 1 << (3*len(squares))
        seen = {tuple(i for i, s in enumerate(squares) if v in s) for v in vertices}
        assert len(seen) == m*n
        for s in squares:
            j, k = min(s)
            dx, dy = (1 if j+2 < m else -1), (1 if k+2 < n else -1)
            j += dx < 0
            k += dy < 0
            a, b, c, d = (j, k), (j+dx, k), (j+dx, k+dy), (j, k+dy)
            assert {a,b,c,d} == s
            path = [d, (j+dx,k+2*dy), (j+2*dx,k+dy), b]
            for v, w in zip(path, path[1:]):
                assert tuple(sorted((v,w))) in edges
                assert {v,w} != {b,d} and not {v,w} <= {a,b,c}
        if m == n == 3:
            check_independence(sorted(vertices), sorted(edges), vertices)
    print("81 square-grid sizes passed")


def check_fermions():
    for n in range(3, 8):
        for i, k in ((0, 1), (n-1, n-2)):
            remote = set(range(2*n)) - {2*k, 2*k+1}
            survivors = []
            for word in range(1 << (2*n)):
                if word & (3 << (2*i)) or bin((word & (3 << (2*k)))).count("1") != 1:
                    continue
                if all(((word >> a) ^ (word >> b)) & 1 == 0
                       for a, b in combinations(remote, 2)):
                    survivors.append(word)
            assert survivors == [1 << (2*k), 1 << (2*k+1)]
    print("Fermion commutant survivors at 3 through 7 sites passed")


if __name__ == "__main__":
    check_rectangles()
    square = list(product(range(3), repeat=2))
    axial = [(v,w) for v,w in combinations(square, 2)
             if sum(abs(i-j) for i,j in zip(v,w)) == 1]
    check_independence(square, axial, [(1,1)])
    check_independence(square, list(combinations(square, 2)), square)
    check_fermions()
