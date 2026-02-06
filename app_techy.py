import streamlit as st

st.title("Hola estoy creando mi pagina web")
st.caption("He creado mi pagina web en el workshop techy.")

st.code("""
import pandas as pd
""")

left, right = st.columns([1, 1], gap="large")

with left:
    st.subheader("Primera columna")

with right:
    st.subheader("Segunda columna")
