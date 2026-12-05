from calculations.cubic_solver import solve_cubic


def test_known_roots():
    # (Z-1)(Z-2)(Z-3) = Z^3 - 6Z^2 + 11Z - 6
    roots = solve_cubic(-6.0, 11.0, -6.0)
    assert len(roots) == 3
    for r, expected in zip(roots, [1.0, 2.0, 3.0]):
        assert abs(r - expected) < 1e-9