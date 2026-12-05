"""Volume molaire, masse volumique, erreur relative."""

from data.constants import R


def molar_volume(Z, T, P):
    """V = Z R T / P   (T en K, P en Pa) -> m3/mol."""
    return Z * R * T / P


def mass_density(Z, T, P, M_g_mol):
    """rho = P M / (Z R T), M converti en kg/mol -> kg/m3."""
    return P * (M_g_mol / 1000.0) / (Z * R * T)


def relative_error(calc, exp):
    """Erreur relative en %."""
    return abs(calc - exp) / exp * 100.0