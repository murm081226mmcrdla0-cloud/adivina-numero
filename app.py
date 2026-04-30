import streamlit as st
import random

st.title("🎲 Adivina el Número")

if "numero" not in st.session_state:
    st.session_state.numero = random.randint(1, 1000)

st.write("Estoy pensando en un número del 1 al 1000 🤔")

intento = st.number_input(
    "Escribe tu número:",
    min_value=1,
    max_value=1000,
    step=1
)

if st.button("Intentar"):

    if intento < st.session_state.numero:
        st.warning("Muy bajo 📉")

    elif intento > st.session_state.numero:
        st.warning("Muy alto 📈")

    else:
        st.success("¡Correcto! 🎉")
        st.balloons()

        st.session_state.numero = random.randint(1, 1000)













