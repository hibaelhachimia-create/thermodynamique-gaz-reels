"""Équation de Soave-Redlich-Kwong (1972)."""

import math
from models.base import CubicEOS
from data.constants import R


class SoaveRedlichKwong(CubicEOS):
    name = "SRK"

    def parameters(self, Tc, Pc, omega, T):
        Tr = T / Tc
        m = 0.480 + 1.574 * omega - 0.176 * omega**2
        alpha = (1 + m * (1 - math.sqrt(Tr))) ** 2
        a = 0.42748 * R**2 * Tc**2 / Pc * alpha
        b = 0.08664 * R * Tc / Pc
        return a, b, alpha

    def coefficients(self, A, B):
        return -1.0, A - B - B**2, -A * B