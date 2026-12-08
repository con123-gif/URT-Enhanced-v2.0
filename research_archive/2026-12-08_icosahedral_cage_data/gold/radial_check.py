"""Exact center-occupancy ceiling for either 13-site scattering rule."""
from fractions import Fraction


def multiply(left, right):
    columns = tuple(zip(*right))
    return tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in columns)
                 for row in left)


def check():
    # The order is rim, center. Rates are in units of the common spoke rate.
    # Every rim site has one spoke to the center. The twelve outgoing rates
    # at the center sum to twelve under either normalized scattering rule.
    rim_to_center = 1
    center_to_rim = 12
    radial = ((-rim_to_center, rim_to_center), (center_to_rim, -center_to_rim))
    decay = rim_to_center + center_to_rim
    identity = ((1, 0), (0, 1))
    assert multiply(radial, radial) == tuple(
        tuple(-decay*entry for entry in row) for row in radial
    )

    # exp(t*Q) = I + (1 - exp(-decay*t))*Q/decay, by the series and Q² = -decay Q.
    stationary = tuple(
        tuple(identity[i][j] + Fraction(radial[i][j], decay) for j in range(2))
        for i in range(2)
    )
    assert multiply(stationary, radial) == ((0, 0), (0, 0))
    upper_bound = stationary[0][1]
    assert upper_bound == Fraction(1, 13)
    assert stationary[1][1] == upper_bound
    print(f"Rim entry: P(center after elapsed t) = {upper_bound} * (1 - exp(-{decay}*lambda*t)).")
    print(f"All nonnegative entry ages and positive clocks: P(center) <= {upper_bound}.")
    print("The same bound applies to every mixture of rim-entry cohorts.")


if __name__ == '__main__':
    check()
