"""Exécution console : propane, T = 300 K, P = 10 bar."""

from data.fluids import FLUIDS, EXPERIMENTAL_DENSITY
from calculations.compare import compare_models

T, P_BAR = 300.0, 10.0
fluid = FLUIDS["Propane"]

for phase in ("liquide", "vapeur"):
    print(f"\n===== Phase retenue : {phase} =====")
    for r in compare_models(fluid, T, P_BAR, phase, EXPERIMENTAL_DENSITY):
        print(f"\n--- {r['model']} ---")
        print(f"a = {r['a']:.6g}   b = {r['b']:.6g} m3/mol   alpha = {r['alpha']}")
        print(f"A = {r['A']:.6g}   B = {r['B']:.6g}")
        print(f"Cubique : Z^3 + ({r['c2']:.6g}) Z^2 + ({r['c1']:.6g}) Z + ({r['c0']:.6g}) = 0")
        print(f"Discriminant = {r['discriminant']:.4g}")
        print(f"Racines réelles : {[round(z, 6) for z in r['roots']]}")
        print(f"Racines admissibles (Z > B) : {[round(z, 6) for z in r['physical_roots']]}")
        print(f"Z retenu = {r['Z']:.6f}   (résidu p(Z) = {r['residual']:.2e})")
        print(f"V = {r['V']:.6e} m3/mol")
        print(f"rho = {r['rho']:.2f} kg/m3   erreur = {r['error']:.2f} %")