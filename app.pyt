import streamlit as st

st.title("🛡️ Kinetic Shield Technologies")
st.write("Sistema operativo en línea funcionando correctamente.")

nivel = st.selectbox("Selecciona nivel:", ["Nivel 1", "Nivel 2", "Nivel 3", "Nivel 4"])
st.write(f"Estás operando en el: {nivel}")

if st.button("Activar cámara"):
    st.camera_input("Captura óptica")
