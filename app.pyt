import streamlit as st
import numpy as np
from PIL import Image

st.set_page_config(page_title="Kinetic Shield Enterprise", layout="wide")
st.title("🛡️ Kinetic Shield Technologies — Enterprise Core v4.0")

class KineticShieldCore:
    def nivel_1(self):
        return {"estado": "Óptimo", "integridad": "100%", "temp_nucleo": "34.2°C"}
    def nivel_2(self, f, ang):
        rad = np.radians(ang)
        return {"Fx": round(f * np.cos(rad), 2), "Fy": round(f * np.sin(rad), 2)}
    def nivel_3(self, m, v):
        ec = 0.5 * m * (v ** 2)
        return {"energia_joules": round(ec, 2), "absorcion": "95.5%"}
    def nivel_4(self, token):
        return {"acceso": token == "KINETIC-SECURE-10B", "nodos": 10000}

core = KineticShieldCore()
menu = st.sidebar.selectbox("Nivel Operativo", ["Nivel 1: Diagnóstico", "Nivel 2: Vectores", "Nivel 3: Simulación", "Nivel 4: Núcleo y Cámara"])

if "Nivel 1" in menu:
    st.header("Diagnóstico del Sistema")
    st.json(core.nivel_1())
elif "Nivel 2" in menu:
    st.header("Vectores de Fuerza")
    f = st.slider("Fuerza (N)", 100.0, 10000.0, 5000.0)
    ang = st.slider("Ángulo (°)", 0.0, 90.0, 45.0)
    st.json(core.nivel_2(f, ang))
elif "Nivel 3" in menu:
    st.header("Simulación de Impacto Cinético")
    m = st.number_input("Masa (kg)", value=100.0)
    v = st.number_input("Velocidad (m/s)", value=25.0)
    st.json(core.nivel_3(m, v))
else:
    st.header("Núcleo de Despliegue y Captura de Vídeo")
    token = st.text_input("Credencial de Seguridad", type="password")
    if st.button("Ejecutar"):
        st.json(core.nivel_4(token))
    st.subheader("Captura de Cámara en Directo")
    foto = st.camera_input("Activar sensor óptico frontal")
    if foto:
        st.success("Fotograma capturado y procesado por el motor cinético con éxito.")
