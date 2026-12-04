"""Check the vacuum-loss rows in the auxiliary-photon converse.

The coefficient of each launched auxiliary Fock pattern includes the
projection onto Bob's fixed loss record and product bra. The checks can
therefore use complex coefficients directly for those patterns.
"""

from math import comb, isclose, prod, sqrt
from random import Random


def auxiliary_patterns(maximum):
    return [
        (first, total - first)
        for total in range(maximum, -1, -1)
        for first in range(total + 1)
    ]


def loss_amplitude(launched, lost, eta):
    if any(loss > count for count, loss in zip(launched, lost)):
        return 0.0
    probability = prod(
        comb(count, loss) * (1 - eta) ** loss * eta ** (count - loss)
        for count, loss in zip(launched, lost)
    )
    return sqrt(probability)


def loss_row(patterns, launched_total, lost, bra, eta):
    row = []
    for pattern in patterns:
        launched = (launched_total - sum(pattern), *pattern)
        amplitude = loss_amplitude(launched, lost, eta)
        survivors = tuple(count - loss for count, loss in zip(launched, lost))
        row.append(amplitude * bra.get(survivors, 0.0))
    return row


def exact_total_patterns(total):
    return [
        (total - first - second, first, second)
        for first in range(total + 1)
        for second in range(total - first + 1)
    ]


def contraction(row, coefficients):
    return sum(entry * coefficient for entry, coefficient in zip(row, coefficients))


def check_deep_loss_rows():
    rng = Random(197)
    for eta in (0.2, 0.875):
        for auxiliary_count in (1, 3):
            patterns = auxiliary_patterns(auxiliary_count)
            for received_total in (1, 2, 3):
                original_loss = (auxiliary_count + 1, 1, 0)
                launched_total = received_total - 1 + sum(original_loss)
                vacuum_bra = {
                    counts: complex(rng.random(), rng.random())
                    for counts in exact_total_patterns(received_total)
                }
                signal_bra = {
                    counts: complex(rng.random(), rng.random())
                    for counts in exact_total_patterns(received_total - 1)
                }
                vacuum_rows = [
                    loss_row(
                        patterns,
                        launched_total,
                        (launched_total - sum(pattern) - received_total, *pattern),
                        vacuum_bra,
                        eta,
                    )
                    for pattern in patterns
                ]
                for index, row in enumerate(vacuum_rows):
                    assert abs(row[index]) > 0
                    assert all(entry == 0 for entry in row[index + 1 :])

                signal_row = loss_row(
                    patterns, launched_total, original_loss, signal_bra, eta
                )
                residual = signal_row.copy()
                weights = [0j for _ in patterns]
                for index in range(len(patterns) - 1, -1, -1):
                    weights[index] = residual[index] / vacuum_rows[index][index]
                    for column, entry in enumerate(vacuum_rows[index]):
                        residual[column] -= weights[index] * entry
                assert max(map(abs, residual)) < 1e-12

                launched_coefficients = [
                    complex(rng.random(), rng.random()) for _ in patterns
                ]
                vacuum_amplitudes = [
                    contraction(row, launched_coefficients) for row in vacuum_rows
                ]
                direct = contraction(signal_row, launched_coefficients)
                reconstructed = contraction(weights, vacuum_amplitudes)
                assert abs(direct - reconstructed) < 1e-12


def check_shallow_cancellation():
    eta = 7 / 8
    patterns = auxiliary_patterns(2)
    coefficients = {(0, 0): 1, (1, 0): 1j}
    amplitudes = [coefficients.get(pattern, 0) for pattern in patterns]
    vacuum_bra = {(2, 0, 0): 1, (1, 1, 0): 1j}
    signal_bra = {(1, 0, 0): 1}
    vacuum_row = loss_row(patterns, 2, (0, 0, 0), vacuum_bra, eta)
    signal_row = loss_row(patterns, 2, (1, 0, 0), signal_bra, eta)
    assert abs(contraction(vacuum_row, amplitudes)) < 1e-12
    expected = sqrt(2 * eta * (1 - eta))
    assert isclose(abs(contraction(signal_row, amplitudes)), expected)


def check_zero_local_vacuum_coefficient():
    eta = 7 / 8
    patterns = auxiliary_patterns(3)
    amplitudes = [int(pattern == (0, 0)) for pattern in patterns]
    vacuum_bra = {(1, 1, 0): 1}
    signal_bra = {(1, 0, 0): 1}
    for lost in exact_total_patterns(3):
        vacuum_row = loss_row(patterns, 5, lost, vacuum_bra, eta)
        assert contraction(vacuum_row, amplitudes) == 0
    signal_row = loss_row(patterns, 5, (4, 0, 0), signal_bra, eta)
    expected = sqrt(5 * eta * (1 - eta) ** 4)
    assert isclose(abs(contraction(signal_row, amplitudes)), expected)


if __name__ == "__main__":
    check_deep_loss_rows()
    check_shallow_cancellation()
    check_zero_local_vacuum_coefficient()
    print("Verified deep-loss triangular rows and both boundary cases.")
