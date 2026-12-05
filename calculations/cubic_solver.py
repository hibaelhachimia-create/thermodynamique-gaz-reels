"""Résolution de l'équation cubique  Z^3 + c2*Z^2 + c1*Z + c0 = 0."""

import numpy as np


def solve_cubic(c2, c1, c0, imag_tol=1e-9):
    """Retourne la liste triée des racines réelles."""
    roots = np.roots([1.0, c2, c1, c0])
    real_roots = [float(r.real) for r in roots if abs(r.imag) < imag_tol]
    return sorted(real_roots)


def polynomial_value(z, c2, c1, c0):
    """Valeur du polynôme en z (doit valoir ~0 pour une racine)."""
    return z**3 + c2 * z**2 + c1 * z + c0


def discriminant(c2, c1, c0):
    """> 0 : trois racines réelles ; < 0 : une seule ; = 0 : racine multiple."""
    return (18 * c2 * c1 * c0 - 4 * c2**3 * c0 + c2**2 * c1**2
            - 4 * c1**3 - 27 * c0**2)