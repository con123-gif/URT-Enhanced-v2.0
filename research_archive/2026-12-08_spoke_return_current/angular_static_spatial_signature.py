"""Verify the zero-field sign correlations of the 13-spin ground states.

Run from the checked-out archive. The centre is gauged to +1, so
reversing all physical spins gives the second representative of each state.
"""

from collections import Counter, deque
from fractions import Fraction
from functools import cmp_to_key
from itertools import combinations, product

from shell_geometry import FACES


def compare_energy(left, right):
    """Compare shell edge sum minus phi times centre-aligned spin sum exactly."""
    edge_delta = left[0] - right[0]
    spin_delta = left[1] - right[1]
    # Twice the energy difference is a + b*sqrt(5).
    a, b = 2 * edge_delta - spin_delta, -spin_delta
    if a == 0 or b == 0 or a * b > 0:
        return (a + b > 0) - (a + b < 0)
    sign_a = 1 if a > 0 else -1
    return sign_a * ((a * a > 5 * b * b) - (a * a < 5 * b * b))


def shell_pairs():
    adjacent = [set() for _ in range(12)]
    for face in FACES:
        for u, v in combinations(face, 2):
            adjacent[u].add(v)
            adjacent[v].add(u)
    shells = {1: [], 2: [], 3: []}
    for root in range(12):
        distance = {root: 0}
        queue = deque([root])
        while queue:
            v = queue.popleft()
            for w in adjacent[v] - distance.keys():
                distance[w] = distance[v] + 1
                queue.append(w)
        for v in range(root + 1, 12):
            shells[distance[v]].append((root, v))
    return shells


def verify_face_rotations(pairs, states):
    distances = {(i, i): 0 for i in range(12)}
    for length, group in pairs.items():
        for i, j in group:
            distances[i, j] = distances[j, i] = length
    for face in FACES:
        labels = {tuple(distances[v, f] for f in face): v for v in range(12)}
        assert len(labels) == 12
        rotation = {v: labels[(c, a, b)] for (a, b, c), v in labels.items()}
        for v in range(12):
            assert rotation[v] != v and rotation[rotation[rotation[v]]] == v
        assert all(distances[rotation[i], rotation[j]] == d
                   for (i, j), d in distances.items())
        assert all(any(s[v] != s[rotation[v]] for v in range(12))
                   for s in states)
    print("Each face rotation splits the 12 vertices into four triples.")
    print("No individual ground-state sign pattern is invariant under it.")


def main():
    pairs = shell_pairs()
    configs = list(product((-1, 1), repeat=12))

    def energy(s):
        return sum(s[i]*s[j] for i, j in pairs[1]), sum(s)

    ground = min(map(energy, configs), key=cmp_to_key(compare_energy))
    states = [s for s in configs if energy(s) == ground]
    assert ground == (-6, 4) and len(states) == 30
    minority_edges = Counter(
        edge for s in states for edge in pairs[1]
        if s[edge[0]] == s[edge[1]] == -1
    )
    assert len(minority_edges) == 30 and set(minority_edges.values()) == {1}
    print("30 centre-fixed ground states, 60 with global reversal")
    print("Every shell edge occurs once as the unique minority-minority edge.")
    for distance, expected in enumerate(
        (Fraction(-1, 5), Fraction(1, 3), Fraction(-1, 3)), 1
    ):
        group = pairs[distance]
        for s in states:
            observed = Fraction(sum(s[i]*s[j] for i, j in group), len(group))
            assert observed == expected
        print(f"distance {distance}: {len(group)} pairs, sign product {expected}")
    verify_face_rotations(pairs, states)


if __name__ == "__main__":
    main()
