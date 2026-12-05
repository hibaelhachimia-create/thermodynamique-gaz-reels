# Thermodynamique des gaz réels : équations d'état cubiques

Projet de thermodynamique (cycle ingénieur, Procédés et Ingénierie Chimique).

## Objectifs
Calculer le facteur de compressibilité Z, le volume molaire et la masse volumique
d'un gaz réel avec les équations cubiques RK, SRK et PR, en distinguant les
racines mathématiques des racines physiquement admissibles.

## Modèles utilisés
Chaque modèle conduit à un polynôme : $Z^3 + c_2 Z^2 + c_1 Z + c_0 = 0$.

**Redlich-Kwong**

$a = 0{,}42748\,\dfrac{R^2 T_c^{2,5}}{P_c}$, $b = 0{,}08664\,\dfrac{R T_c}{P_c}$,
$A = \dfrac{aP}{R^2T^{2,5}}$, $B = \dfrac{bP}{RT}$

$Z^3 - Z^2 + (A - B - B^2)Z - AB = 0$

**Soave-Redlich-Kwong**

$a = 0{,}42748\,\dfrac{R^2 T_c^2}{P_c}\,\alpha$, $b = 0{,}08664\,\dfrac{R T_c}{P_c}$,
$\alpha = [1 + m(1-\sqrt{T_r})]^2$, $m = 0{,}480 + 1{,}574\omega - 0{,}176\omega^2$,
$A = \dfrac{aP}{R^2T^2}$, $B = \dfrac{bP}{RT}$

$Z^3 - Z^2 + (A - B - B^2)Z - AB = 0$

**Peng-Robinson**

$a = 0{,}45724\,\dfrac{R^2 T_c^2}{P_c}\,\alpha$, $b = 0{,}07780\,\dfrac{R T_c}{P_c}$,
$m = 0{,}37464 + 1{,}54226\omega - 0{,}26992\omega^2$

$Z^3 - (1-B)Z^2 + (A - 2B - 3B^2)Z - (AB - B^2 - B^3) = 0$

**Grandeurs finales :** $V = \dfrac{ZRT}{P}$, $\rho = \dfrac{PM}{ZRT}$,
erreur relative $= \dfrac{|\rho_{calc}-\rho_{exp}|}{\rho_{exp}}\times 100$.

**Choix de la racine :** condition $Z > B$ ; plus petite racine = liquide,
plus grande = vapeur ; la racine intermédiaire (instable) est écartée.

## Architecture
```
models/         équations d'état (RK, SRK, PR)
calculations/   solveur cubique, choix de racine, masse volumique
visualization/  graphiques
data/           constantes et propriétés des fluides
tests/          tests automatiques (pytest)
app.py          interface Streamlit
main.py         exécution console
```

## Bibliothèques
NumPy, Matplotlib, Pandas, Streamlit, Pytest.

## Installation (Windows / PowerShell)
```powershell
git clone https://github.com/hibaelhachimia-create/thermodynamique-gaz-reels.git
cd thermodynamique-gaz-reels
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Exécution
```powershell
python main.py          # calcul en console
streamlit run app.py    # interface graphique
python -m pytest -v     # tests (13 tests)
```

## Exemple : propane, T = 300 K, P = 10 bar
Données : Tc = 369,8 K ; Pc = 42,5 bar ; ω = 0,152 ; M = 44,1 g/mol ;
ρ expérimentale = 434 kg/m³ (valeur du cours).

Les trois modèles donnent trois racines réelles (discriminant > 0).

**Phase liquide (plus petite racine) :**

| Modèle | Z retenu | ρ calculée (kg/m³) | Erreur relative (%) |
|--------|----------|--------------------|---------------------|
| RK     | 0,040631 | 435,16             | 0,27                |
| SRK    | 0,039457 | 448,11             | 3,25                |
| PR     | 0,034771 | 508,51             | 17,17               |

**Phase vapeur (plus grande racine) :**

| Modèle | Z retenu | ρ calculée (kg/m³) |
|--------|----------|--------------------|
| RK     | 0,833455 | 21,21              |
| SRK    | 0,825247 | 21,43              |
| PR     | 0,814781 | 21,70              |

La valeur expérimentale de 434 kg/m³ correspond à un liquide ; elle n'est
comparée qu'à la racine liquide.

## Validation
- Les coefficients et les racines sont vérifiés par 13 tests automatiques.
- Chaque racine est remplacée dans le polynôme (résidu de l'ordre de 1e-16).
- Cohérence des unités : $\rho \times V = M$ (testé).

## Limites
La phase (liquide ou vapeur) est choisie par l'utilisateur. La détermination
rigoureuse de la phase stable, lorsque trois racines coexistent, nécessiterait
l'égalité des fugacités (non implémentée).

## Références
- Smith, J. M., Van Ness, H. C., Abbott, M. M., *Introduction to Chemical Engineering Thermodynamics*.
- Redlich, O., Kwong, J. N. S., *Chem. Rev.*, 44 (1949), 233.
- Soave, G., *Chem. Eng. Sci.*, 27 (1972), 1197.
- Peng, D.-Y., Robinson, D. B., *Ind. Eng. Chem. Fundam.*, 15 (1976), 59.
- Cours de thermodynamique (à compléter).