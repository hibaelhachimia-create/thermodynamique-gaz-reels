"""Classe commune aux trois équations d'état cubiques."""

from calculations.cubic_solver import solve_cubic, polynomial_value, discriminant
from calculations.compressibility import select_root
from calculations.density import molar_volume, mass_density, relative_error
from data.constants import R


class CubicEOS:
    name = "Base"

    def parameters(self, Tc, Pc, omega, T):
        raise NotImplementedError

    def reduced_parameters(self, a, b, T, P):
        A = a * P / (R * T) ** 2
        B = b * P / (R * T)
        return A, B

    def coefficients(self, A, B):
        raise NotImplementedError

    def solve(self, fluid, T, P_bar, phase="liquide", rho_exp=None):
        Tc, Pc_bar = fluid["Tc"], fluid["Pc"]
        omega, M = fluid["omega"], fluid["M"]
        Pc = Pc_bar * 1e5      # bar -> Pa
        P = P_bar * 1e5        # bar -> Pa

        a, b, alpha = self.parameters(Tc, Pc, omega, T)
        A, B = self.reduced_parameters(a, b, T, P)
        c2, c1, c0 = self.coefficients(A, B)

        roots = solve_cubic(c2, c1, c0)
        Z, physical = select_root(roots, B, phase)

        rho = mass_density(Z, T, P, M)
        return {
            "model": self.name, "T": T, "P_bar": P_bar, "phase": phase,
            "a": a, "b": b, "alpha": alpha, "A": A, "B": B,
            "c2": c2, "c1": c1, "c0": c0,
            "discriminant": discriminant(c2, c1, c0),
            "roots": roots, "physical_roots": physical,
            "Z": Z,
            "residual": polynomial_value(Z, c2, c1, c0),
            "V": molar_volume(Z, T, P),
            "rho": rho,
            "error": relative_error(rho, rho_exp) if rho_exp else None,
        }