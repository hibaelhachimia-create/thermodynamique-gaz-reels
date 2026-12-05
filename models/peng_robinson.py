"""Équation de Peng-Robinson (1976)."""

import math
from models.base import CubicEOS
from data.constants import R


class PengRobinson(CubicEOS):
    name = "PR"

    def parameters(self, Tc, Pc, omega, T):
        Tr = T / Tc
        m = 0.37464 + 1.54226 * omega - 0.26992 * omega**2
        alpha = (1 + m * (1 - math.sqrt(Tr))) ** 2
        a = 0.45724 * R**2 * Tc**2 / Pc * alpha
        b = 0.07780 * R * Tc / Pc
        return a, b, alpha

    def coefficients(self, A, B):
        return -(1.0 - B), A - 2 * B - 3 * B**2, -(A * B - B**2 - B**3)