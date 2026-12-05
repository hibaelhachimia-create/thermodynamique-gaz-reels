import pytest
from data.fluids import FLUIDS
from models import MODELS
from calculations.cubic_solver import polynomial_value

fluid = FLUIDS["Propane"]
model = MODELS["PR"]


def test_roots_satisfy_polynomial():
    r = model.solve(fluid, 300.0, 10.0, "liquide")
    for z in r["roots"]:
        assert abs(polynomial_value(z, r["c2"], r["c1"], r["c0"])) < 1e-8


def test_coefficients_formula():
    r = model.solve(fluid, 300.0, 10.0, "liquide")
    A, B = r["A"], r["B"]
    assert r["c2"] == pytest.approx(-(1 - B))
    assert r["c1"] == pytest.approx(A - 2 * B - 3 * B**2)
    assert r["c0"] == pytest.approx(-(A * B - B**2 - B**3))


def test_alpha_is_one_at_critical_temperature():
    r = model.solve(fluid, fluid["Tc"], 10.0, "vapeur")
    assert r["alpha"] == pytest.approx(1.0)


def test_density_consistency():
    r = model.solve(fluid, 300.0, 10.0, "liquide")
    assert r["rho"] * r["V"] == pytest.approx(fluid["M"] / 1000.0)