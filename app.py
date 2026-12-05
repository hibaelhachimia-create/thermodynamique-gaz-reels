"""Interface Streamlit : équations d'état cubiques des gaz réels."""

import pandas as pd
import streamlit as st

from data.fluids import FLUIDS, EXPERIMENTAL_DENSITY
from models import MODELS
from calculations.compare import compare_models
from visualization.plots import plot_Z, plot_density, plot_roots

st.set_page_config(page_title="Gaz réels : équations cubiques",
                   page_icon="🧪", layout="wide")

# ---------------- Barre latérale : saisie ----------------
st.sidebar.title("Paramètres")
fluid_name = st.sidebar.selectbox("Fluide", list(FLUIDS) + ["Personnalisé"])
if fluid_name == "Personnalisé":
    fluid = {
        "Tc": st.sidebar.number_input("Tc (K)", value=369.8, min_value=1.0),
        "Pc": st.sidebar.number_input("Pc (bar)", value=42.5, min_value=0.1),
        "omega": st.sidebar.number_input("Facteur acentrique ω", value=0.152,
                                         format="%.3f"),
        "M": st.sidebar.number_input("Masse molaire M (g/mol)", value=44.1,
                                     min_value=0.1),
    }
else:
    fluid = FLUIDS[fluid_name]

T = st.sidebar.number_input("Température T (K)", value=300.0, min_value=1.0)
P = st.sidebar.number_input("Pression P (bar)", value=10.0, min_value=0.001)
model_name = st.sidebar.selectbox("Modèle thermodynamique", list(MODELS))
phase = st.sidebar.radio("Phase recherchée", ["liquide", "vapeur"])

default_rho = EXPERIMENTAL_DENSITY if fluid_name == "Propane" else 0.0
rho_in = st.sidebar.number_input("ρ expérimentale (kg/m³, 0 = inconnue)",
                                 value=default_rho, min_value=0.0)
st.sidebar.caption("434 kg/m³ n'est valable que pour le propane à 300 K et 10 bar.")
rho_exp = rho_in if rho_in > 0 else None

# ---------------- Calculs ----------------
try:
    result = MODELS[model_name].solve(fluid, T, P, phase, rho_exp)
    all_results = compare_models(fluid, T, P, phase, rho_exp)
except ValueError as e:
    st.error(f"Calcul impossible : {e}")
    st.stop()

# ---------------- Onglets ----------------
tab_home, tab_calc, tab_comp, tab_graph = st.tabs(
    ["Accueil", "Calcul détaillé", "Comparaison RK / SRK / PR", "Graphiques"])

with tab_home:
    st.title("Équations d'état cubiques des gaz réels")
    st.markdown(
        "Projet de thermodynamique : calcul du **facteur de compressibilité Z**, "
        "du volume molaire et de la masse volumique avec les équations de "
        "**Redlich-Kwong**, **Soave-Redlich-Kwong** et **Peng-Robinson**.")
    st.markdown(
        "**Méthode :** calcul de a, b (et α), puis A et B, construction du "
        "polynôme en Z, résolution, puis tri des racines mathématiques pour "
        "ne garder que la racine physique.")
    st.latex(r"Z^3 + c_2 Z^2 + c_1 Z + c_0 = 0")
    st.info("Renseignez le fluide et les conditions dans la barre latérale.")

with tab_calc:
    st.header(f"Calcul détaillé : modèle {model_name}")
    c1, c2, c3 = st.columns(3)
    c1.metric("Z retenu", f"{result['Z']:.5f}")
    c2.metric("Volume molaire (m³/mol)", f"{result['V']:.4e}")
    c3.metric("Masse volumique (kg/m³)", f"{result['rho']:.2f}")
    if result["error"] is not None:
        st.metric("Erreur relative vs expérience", f"{result['error']:.2f} %")

    st.subheader("Paramètres intermédiaires")
    st.table(pd.DataFrame({
        "Grandeur": ["a", "b (m³/mol)", "α", "A", "B"],
        "Valeur": [f"{result['a']:.6g}", f"{result['b']:.6g}",
                   "—" if result["alpha"] is None else f"{result['alpha']:.6g}",
                   f"{result['A']:.6g}", f"{result['B']:.6g}"],
    }))

    st.subheader("Équation cubique")
    st.latex(rf"Z^3 + ({result['c2']:.6g})Z^2 + ({result['c1']:.6g})Z "
             rf"+ ({result['c0']:.6g}) = 0")
    st.write(f"Discriminant = {result['discriminant']:.4g} "
             "(> 0 : trois racines réelles ; < 0 : une seule).")

    st.subheader("Racines")
    st.table(pd.DataFrame({
        "Racine Z": [f"{z:.6f}" for z in result["roots"]],
        "Z > B (admissible)": ["oui" if z > result["B"] else "non"
                               for z in result["roots"]],
        "p(Z) (vérification)": [
            f"{z**3 + result['c2']*z**2 + result['c1']*z + result['c0']:.2e}"
            for z in result["roots"]],
    }))
    st.write(f"Racine retenue pour la phase **{phase}** : Z = {result['Z']:.6f}")

with tab_comp:
    st.header("Comparaison des trois modèles")
    df = pd.DataFrame([{
        "Modèle": r["model"],
        "a": r["a"], "b (m³/mol)": r["b"], "alpha": r["alpha"],
        "A": r["A"], "B": r["B"],
        "Racines réelles": " ; ".join(f"{z:.6f}" for z in r["roots"]),
        "Z retenu": r["Z"], "V (m³/mol)": r["V"],
        "ρ calculée (kg/m³)": r["rho"], "Erreur (%)": r["error"],
    } for r in all_results])
    st.dataframe(df, use_container_width=True)
    st.download_button("Télécharger les résultats (CSV)",
                       df.to_csv(index=False, sep=";").encode("utf-8-sig"),
                       file_name="resultats_gaz_reels.csv", mime="text/csv")

with tab_graph:
    st.header("Visualisations")
    col1, col2 = st.columns(2)
    col1.pyplot(plot_Z(all_results))
    col2.pyplot(plot_density(all_results, rho_exp))
    st.subheader("Racines des équations cubiques")
    st.pyplot(plot_roots(all_results))