"""Équation de Redlich-Kwong (1949)."""

from models.base import CubicEOS
from data.constants import R


class RedlichKwong(CubicEOS):
    name = "RK"

    def parameters(self, Tc, Pc, omega, T):
        a = 0.42748 * R**2 * Tc**2.5 / Pc
        b = 0.08664 * R * Tc / Pc
        return a, b, None

    def reduced_parameters(self, a, b, T, P):
        A = a * P / (R**2 * T**2.5)
        B = b * P / (R * T)
        return A, B

    def coefficients(self, A, B):
        return -1.0, A - B - B**2, -A * B