import pytest
from data.fluids import FLUIDS
from models import MODELS
from calculations.cubic_solver import polynomial_value

fluid = FLUIDS["Propane"]
model = MODELS["RK"]


def test_roots_satisfy_polynomial():
    r = model.solve(fluid, 300.0, 10.0, "liquide")
    for z in r["roots"]:
        assert abs(polynomial_value(z, r["c2"], r["c1"], r["c0"])) < 1e-8


def test_coefficients_formula():
    r = model.solve(fluid, 300.0, 10.0, "liquide")
    A, B = r["A"], r["B"]
    assert r["c2"] == -1.0
    assert r["c1"] == pytest.approx(A - B - B**2)
    assert r["c0"] == pytest.approx(-A * B)


def test_physical_root_and_density_consistency():
    r = model.solve(fluid, 300.0, 10.0, "liquide")
    assert r["Z"] > r["B"]
    assert r["rho"] * r["V"] == pytest.approx(fluid["M"] / 1000.0)


def test_ideal_gas_limit():
    r = model.solve(fluid, 500.0, 0.01, "vapeur")
    assert r["Z"] == pytest.approx(1.0, abs=1e-3)