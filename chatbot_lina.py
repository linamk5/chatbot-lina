
import streamlit as st
import pandas as pd

# Chargement des données
@st.cache_data
def load_data():
    absences = pd.read_csv("Absences.csv", sep=";", on_bad_lines='skip')
    ventes = pd.read_csv("Fact_Vente.csv", sep=";", on_bad_lines='skip')
    recrutements = pd.read_csv("Recru_.csv", sep=";", on_bad_lines='skip')
    formations = pd.read_csv("Formation_.csv", sep=";", on_bad_lines='skip')
    heures_supp = pd.read_csv("HS.csv", sep=";", on_bad_lines='skip')
    fact_rh = pd.read_csv("Fact_RH.csv", sep=";", on_bad_lines='skip')
    dates = pd.read_csv("dim_date.csv", sep=";", on_bad_lines='skip')
    return absences, ventes, recrutements, formations, heures_supp, fact_rh, dates

absences, ventes, recrutements, formations, heures_supp, fact_rh, dates = load_data()

# Interface
st.title("🤖 Chatbot RH / Commercial – Mémoire Lina")
question = st.text_input("Posez une question liée aux données RH ou commerciales :")

# Réponses simples
if question:
    q = question.lower()
    if "absence" in q:
        st.success(f"Nombre total d'absences : {len(absences)}")
    elif "recrutement" in q:
        st.success(f"Nombre total de recrutements : {len(recrutements)}")
    elif "formation" in q:
        st.success(f"Nombre total de formations : {len(formations)}")
    elif "heures supp" in q or "heures supplémentaires" in q:
        st.success(f"Nombre total d’enregistrements d’heures supplémentaires : {len(heures_supp)}")
    elif "vente" in q or "chiffre d'affaires" in q:
        if 'Montant_Vente' in ventes.columns:
            ca = ventes['Montant_Vente'].sum()
            st.success(f"Chiffre d'affaires total : {ca:.2f} DT")
        else:
            st.warning("La colonne 'Montant_Vente' est manquante dans le fichier de ventes.")
    elif "action rh" in q:
        st.success(f"Nombre total d’actions RH enregistrées : {len(fact_rh)}")
    else:
        st.warning("Désolé, je ne comprends pas encore cette question. Essayez avec : 'absences', 'ventes', 'recrutements'...")
