"""Small direct loss-channel check for the candidate weak-light receiver."""

from collections import defaultdict
from fractions import Fraction
from math import comb, cos, isclose, pi, sin, sqrt


def loss_amplitude(occupation, lost, eta):
    return sqrt(comb(occupation, lost) * eta ** (occupation - lost) * (1 - eta) ** lost)


def block_records(reference, eta, tag_stations=()):
    n = len(reference) - 1
    # In each block keep the populations of vacuum and of both signal branches,
    # followed by the real off-diagonal amplitude of the one-photon block.
    records = defaultdict(lambda: [0.0, 0.0, 0.0, 0.0])
    for lost_a in range(n + 1):
        for lost_b in range(n + 1 - lost_a):
            signal_branches = defaultdict(lambda: [0.0, 0.0])
            for initial_a in range(lost_a, n - lost_b + 1):
                initial_b = n - initial_a
                remain_a = initial_a - lost_a
                remain_b = initial_b - lost_b
                amplitude = sqrt(reference[initial_a])
                amplitude *= loss_amplitude(initial_a, lost_a, eta)
                amplitude *= loss_amplitude(initial_b, lost_b, eta)
                for a, b in ((0, 0), (1, 0), (0, 1)):
                    key = (remain_a + a, remain_b + b)
                    source_occupations = (a, b)
                    initial_occupations = (initial_a, initial_b)
                    key += tuple(
                        (initial_occupations[station] + source_occupations[station]) % 2
                        for station in tag_stations
                    )
                    if a + b == 0:
                        records[key][0] += amplitude**2
                    else:
                        signal_branches[key][b] = amplitude
            for key, (left, right) in signal_branches.items():
                records[key][1] += left**2
                records[key][2] += right**2
                records[key][3] += left * right
    return records


def linear_fisher_coefficient(records):
    return sum(
        2 * cross**2 / (left + right)
        for vacuum, left, right, cross in records.values()
        if vacuum == 0 and left + right > 0
    )


def check_receiver(n, eta):
    reference = [comb(n, k) / 2**n for k in range(n + 1)]
    tagged = block_records(reference, eta, (0, 1))
    untagged = block_records(reference, eta)
    for records in (tagged, untagged):
        for column in range(3):
            assert isclose(sum(row[column] for row in records.values()), 1.0)

    for (q_a, q_b, tag_a, tag_b), (vacuum, _, _, cross) in tagged.items():
        if (tag_a + tag_b) % 2 == (n + 1) % 2:
            assert vacuum == 0
        if cross:
            assert (tag_a + tag_b) % 2 == (n + 1) % 2
            assert q_a and q_b

    tagged_coefficient = eta**2 * linear_fisher_coefficient(tagged)
    expected = eta**2 - eta * (1 - (1 - eta) ** (n + 1)) / (n + 1)
    assert isclose(tagged_coefficient, expected, abs_tol=1e-14)
    assert isclose(linear_fisher_coefficient(untagged), eta**n * n / (n + 1))
    for (q_a, q_b), (vacuum, _, _, cross) in untagged.items():
        if cross and q_a + q_b <= n:
            assert vacuum > 0
    return tagged_coefficient


def check_one_tag():
    eta = 7 / 8
    n = 3
    reference = (3 / 16, 5 / 16, 5 / 16, 3 / 16)
    records = block_records(reference, eta, (0,))
    accepted = {
        key: row for key, row in records.items()
        if key[0] + key[1] == n + 1
        or (key[0] + key[1] == n and key[2] != key[0] % 2)
    }
    assert all(row[0] == 0 for row in accepted.values())
    coefficient = eta * linear_fisher_coefficient(accepted)
    assert isclose(coefficient, Fraction(4052545, 7471104), abs_tol=1e-14)
    assert coefficient > eta**2 * (12 - 8 * sqrt(2))
    return coefficient


def check_fixed_pulse():
    eta = 7 / 8
    n = 3
    reference = [comb(n, k) / 2**n for k in range(n + 1)]
    records = block_records(reference, eta, (0, 1))
    ratio = (1 + 1 / sqrt(3)) / sqrt(2)
    angles = {
        q: pi * sqrt(q) * (1 + (1 / sqrt(3) - 1) * (q - 1) / 2) / (1 + ratio)
        for q in (1, 2, 3)
    }
    total = 0.0
    for (q_a, q_b, _, _), (vacuum, left, right, cross) in records.items():
        if cross == 0:
            continue
        assert vacuum == 0
        block_mass = (left + right) / 2
        offset = -block_mass * cos(angles[q_a]) * cos(angles[q_b])
        slope = cross * sin(angles[q_a]) * sin(angles[q_b])
        total += block_mass * slope**2 / (block_mass**2 - offset**2)
    coefficient = eta**2 * total
    deviation = pi * (ratio - 1) / (2 * (ratio + 1))
    lower = cos(deviation)**4 * Fraction(71687, 131072)
    assert coefficient >= lower > eta**2 * (12 - 8 * sqrt(2))
    return coefficient, lower


if __name__ == "__main__":
    for n in range(1, 11):
        for eta in (0.1, 0.3, 0.5, 0.8, 7 / 8, 0.9, 0.99):
            check_receiver(n, eta)
    print("70 direct Fock checks passed.")
    for eta in (4 / 5, 7 / 8):
        tagged = check_receiver(3, eta)
        bare = eta**2 * (12 - 8 * sqrt(2))
        other_budgets = (eta / 2, eta**3 * 25 / 32, eta**4 * cos(pi / 6), eta**5)
        assert max(other_budgets) < bare < tagged
        print(f"eta={eta}: tagged {tagged:.8f}, two-mode optimum {bare:.8f}")
    one_tag = check_one_tag()
    pulse, pulse_bound = check_fixed_pulse()
    print(f"eta=0.875: one tag {one_tag:.8f}, fixed pulse {pulse:.8f} (bound {pulse_bound:.8f})")
