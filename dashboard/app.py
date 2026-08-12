import streamlit as st

from utils.branding import mostrar_logo


st.set_page_config(
    page_title="Marketing Analytics",
    layout="wide"
)


mostrar_logo()


st.title("Marketing Analytics")

st.write("""
Segmentação de clientes e análise causal de campanhas de marketing.
""")
