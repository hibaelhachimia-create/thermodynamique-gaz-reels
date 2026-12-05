"""Choix de la racine physiquement admissible."""


def select_root(roots, B, phase="liquide"):
    """Condition physique : V > b, soit Z > B.
    Plus petite racine = liquide, plus grande = vapeur.
    La racine intermédiaire (instable) n'est jamais retenue.
    """
    physical = [z for z in roots if z > B]
    if not physical:
        raise ValueError("Aucune racine physiquement admissible (Z > B).")
    z = min(physical) if phase == "liquide" else max(physical)
    return z, physical