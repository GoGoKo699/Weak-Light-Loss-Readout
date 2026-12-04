"""Exact checks for the four-auxiliary-photon weak-light comparison."""

from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import comb


LEGS = ("A1", "A2", "B1", "B2")
INDEPENDENT_EDGES = (("A1", "B1"), ("A2", "B2"))
CORRELATED_EDGES = tuple(product(LEGS[:2], LEGS[2:]))
ETA = Fraction(7, 8)
Q = 1 - ETA
N_BULK = 3


def bell_tag_state(edges):
    """Give the equal-amplitude basis words of the tensor product of edge Bell states.

    A degree-two leg is one photon whose four rails carry the two incident
    logical qubits. Each logical qubit is indexed by its edge and optical arm.
    """
    qubits = tuple((edge, arm) for edge in edges for arm in (0, 1))
    words = tuple(
        tuple(bits[edges.index(edge)] for edge, _ in qubits)
        for bits in product((0, 1), repeat=len(edges))
    )
    return qubits, words


def available_edges(edges, survivors):
    return tuple(edge for edge in edges if all(leg in survivors for leg in edge))


def selected_edge_record(qubits, words, edge, x_a, x_b):
    """Return vacuum weight, both signal weights, and their coherence.

    The selected edge is read in local X bases after a signal-controlled Z
    on each end. All other qubits, including erased legs, are traced out.
    """
    index_a = qubits.index((edge, 0))
    index_b = qubits.index((edge, 1))
    branches = [defaultdict(int) for _ in range(3)]
    for word in words:
        z_a, z_b = word[index_a], word[index_b]
        unmeasured = tuple(
            bit for index, bit in enumerate(word) if index not in (index_a, index_b)
        )
        x_sign = (-1) ** (x_a * z_a + x_b * z_b)
        branches[0][unmeasured] += x_sign
        branches[1][unmeasured] += x_sign * (-1) ** z_a
        branches[2][unmeasured] += x_sign * (-1) ** z_b

    normalization = 4 * len(words)
    probabilities = tuple(
        Fraction(sum(value * value for value in branch.values()), normalization)
        for branch in branches
    )
    coherence = Fraction(
        sum(value * branches[2][key] for key, value in branches[1].items()),
        normalization,
    )
    return probabilities, coherence


def check_failed_edge_mask(qubits, words, survivors):
    """Verify full support on the surviving logical qubits without a whole edge."""
    observed = tuple(index for index, (edge, arm) in enumerate(qubits) if edge[arm] in survivors)
    erased = tuple(index for index in range(len(qubits)) if index not in observed)
    by_environment = defaultdict(list)
    for word in words:
        by_environment[tuple(word[index] for index in erased)].append(
            tuple(word[index] for index in observed)
        )
    density = defaultdict(int)
    for observed_words in by_environment.values():
        for left, right in product(observed_words, repeat=2):
            density[left, right] += 1
    observed_basis = tuple(product((0, 1), repeat=len(observed)))
    for left, right in product(observed_basis, repeat=2):
        expected = Fraction(1, len(observed_basis)) if left == right else 0
        assert Fraction(density[left, right], len(words)) == expected


def check_graph_mask(edges, survivors):
    qubits, words = bell_tag_state(edges)
    valid = available_edges(edges, survivors)
    if not valid:
        check_failed_edge_mask(qubits, words, survivors)
        return False
    for edge in valid:
        for x_a, x_b in product((0, 1), repeat=2):
            probabilities, coherence = selected_edge_record(qubits, words, edge, x_a, x_b)
            if x_a == x_b:
                assert probabilities == (Fraction(1, 2), 0, 0)
                assert coherence == 0
            else:
                assert probabilities == (0, Fraction(1, 2), Fraction(1, 2))
                assert coherence == Fraction(1, 2)
    return True


def dual_rail_branch_records(words, survivors):
    """Apply signal-controlled X and record measured rails and erased rails."""
    branches = [defaultdict(int) for _ in range(3)]
    for word in words:
        environment = tuple(bit for leg, bit in zip(LEGS, word) if leg not in survivors)
        for signal_arm, branch in zip(("", "A", "B"), branches):
            record = tuple(
                bit ^ (leg[0] == signal_arm)
                for leg, bit in zip(LEGS, word)
                if leg in survivors
            )
            branch[record, environment] += 1
    return branches


def check_dual_rail_cross_mask(survivors):
    """Check two codes under cross-arm survival after two erasures."""
    assert len(survivors) == 2 and survivors[0][0] == "A" and survivors[1][0] == "B"
    environments = tuple(product((0, 1), repeat=2))
    ghz_words = ((0, 0, 0, 0), (1, 1, 1, 1))
    branches = dual_rail_branch_records(ghz_words, survivors)
    for record in product((0, 1), repeat=2):
        keys = tuple((record, environment) for environment in environments)
        weights = tuple(sum(Fraction(branch[key] ** 2, 2) for key in keys)
                        for branch in branches)
        if record[0] == record[1]:
            assert weights == (Fraction(1, 2), 0, 0)
        else:
            assert weights == (0, Fraction(1, 2), Fraction(1, 2))
        assert all(branches[1][key] * branches[2][key] == 0 for key in keys)

    w_words = tuple(tuple(int(index == position) for index in range(len(LEGS)))
                    for position in range(len(LEGS)))
    branches = dual_rail_branch_records(w_words, survivors)
    keys = tuple(((1, 1), environment) for environment in environments)
    weights = tuple(sum(Fraction(branch[key] ** 2, 4) for key in keys)
                    for branch in branches)
    coherence = sum(Fraction(branches[1][key] * branches[2][key], 4) for key in keys)
    assert weights == (0, Fraction(1, 4), Fraction(1, 4))
    assert coherence == Fraction(1, 4)


def bulk_coefficients():
    with_tag = sum(
        comb(N_BULK, m) * ETA**m * Q ** (N_BULK - m) * Fraction(m, m + 1)
        for m in range(N_BULK + 1)
    )
    without_tag = ETA**N_BULK * Fraction(N_BULK, N_BULK + 1)
    assert with_tag == Fraction(1463, 2048)
    assert without_tag == Fraction(1029, 2048)
    return with_tag, without_tag


def main():
    with_tag, without_tag = bulk_coefficients()
    graph_edges = (INDEPENDENT_EDGES, CORRELATED_EDGES)
    success = [Fraction(0), Fraction(0)]
    fisher = [Fraction(0), Fraction(0)]
    total_weight = Fraction(0)
    print("mask A1 A2 B1 B2 | mask probability | two Bell tags | correlated tag")
    for mask in product((0, 1), repeat=len(LEGS)):
        survivors = tuple(leg for leg, is_present in zip(LEGS, mask) if is_present)
        weight = ETA ** len(survivors) * Q ** (len(LEGS) - len(survivors))
        total_weight += weight
        heralds = tuple(check_graph_mask(edges, survivors) for edges in graph_edges)
        if len(survivors) == 2 and survivors[0][0] == "A" and survivors[1][0] == "B":
            check_dual_rail_cross_mask(survivors)
        for strategy, has_herald in enumerate(heralds):
            success[strategy] += weight * has_herald
            fisher[strategy] += weight * (with_tag if has_herald else without_tag)
        mask_text = " ".join(map(str, mask))
        use = tuple("Bell herald" if value else "no-bulk-loss fallback" for value in heralds)
        print(f"{mask_text:>15} | {str(weight):>16} | {use[0]:>21} | {use[1]}")
    assert total_weight == 1
    assert success == [Fraction(3871, 4096), Fraction(3969, 4096)]
    assert fisher == [Fraction(2947399, 4194304), Fraction(2968665, 4194304)]
    for name, probability, coefficient in zip(("two Bell tags", "correlated tag"), success, fisher):
        print(f"{name}: herald probability {probability}; F/epsilon = {coefficient} = {float(coefficient):.10f}")


if __name__ == "__main__":
    main()
