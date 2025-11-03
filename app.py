import streamlit as st
from datetime import date

st.set_page_config(page_title="Mint Polska", layout="wide")
st.title("Mint Polska – Twoje finanse rodzinne 👨‍👩‍👧‍👦")

st.header("Dodaj cel finansowy")
goal = st.text_input("Cel", "Dom 120 m²")
amount = st.number_input(
    "Kwota docelowa (PLN)", 
    min_value=1, max_value=10_000_000, value=350000, step=1000
)
target_date = st.date_input("Data realizacji", date(2031, 12, 31))
current = st.number_input(
    "Odłożone (PLN)",
    min_value=0, max_value=10_000_000, value=25000, step=1000
)

if "goals" not in st.session_state:
    st.session_state["goals"] = []

if st.button("Zapisz cel"):
    st.session_state["goals"].append({
        "name": goal,
        "target": amount,
        "current": current,
        "target_date": target_date
    })
    st.success(f'Dodano cel: {goal}')

if st.session_state["goals"]:
    st.subheader("Twoje cele finansowe:")
    for idx, g in enumerate(st.session_state["goals"], 1):
        st.markdown(f"**{idx}. {g['name']}**")
        st.write(f"Cel: {g['target']} PLN do {g['target_date']}")
        st.write(f"Odłożone: {g['current']} PLN")
        st.write(f"Pozostało: {g['target'] - g['current']} PLN")
        st.progress(float(g["current"]) / float(g["target"]))
        st.markdown("---")
else:
    st.info("Nie masz jeszcze żadnych zapisanych celów.")