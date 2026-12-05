"""Comparaison des trois modèles dans les mêmes conditions."""

from models import MODELS


def compare_models(fluid, T, P_bar, phase="liquide", rho_exp=None):
    return [model.solve(fluid, T, P_bar, phase, rho_exp)
            for model in MODELS.values()]