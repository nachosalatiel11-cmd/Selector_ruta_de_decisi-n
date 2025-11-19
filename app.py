import streamlit as st

st.set_page_config(page_title="Selector de Pruebas Estadísticas", layout="centered")

st.title("🔍 Selector de Prueba Estadística")
st.write("Esta herramienta te ayuda a decidir qué prueba aplicar según tu contexto (basado en el Ejercicio 1).")

# -------------------------------
# 1. Tipo de objetivo
# -------------------------------
st.subheader("1️⃣ ¿Qué quieres analizar?")
objetivo = st.selectbox(
    "Selecciona tu objetivo principal:",
    [
        "Comparar grupos",
        "Correlación entre variables",
        "Predicción (regresión)"
    ]
)

# -------------------------------
# 2. Decisión según objetivo
# -------------------------------
if objetivo == "Comparar grupos":
    st.subheader("2️⃣ Número de grupos")
    grupos = st.selectbox("¿Cuántos grupos vas a comparar?", ["2 grupos", "Más de 2 grupos"])

    st.subheader("3️⃣ Tipo de muestras")
    muestras = st.selectbox("Las muestras son:", ["Independientes", "Relacionadas / pareadas"])

    st.subheader("4️⃣ Normalidad")
    normalidad = st.selectbox("¿Tus datos cumplen normalidad?", ["Sí", "No"])

    # DECISIONES
    st.subheader("📌 Resultado:")

    # 2 GRUPOS
    if grupos == "2 grupos":
        if muestras == "Independientes":
            if normalidad == "Sí":
                st.success("✅ **t de Student para muestras independientes (Paramétrica)**")
            else:
                st.success("✅ **U de Mann-Whitney (No paramétrica)**")
        
        elif muestras == "Relacionadas / pareadas":
            if normalidad == "Sí":
                st.success("✅ **t de Student para muestras relacionadas (Paramétrica)**")
            else:
                st.success("✅ **Wilcoxon (No paramétrica)**")

    # MÁS DE 2 GRUPOS
    if grupos == "Más de 2 grupos":
        if muestras == "Independientes":
            if normalidad == "Sí":
                st.success("✅ **ANOVA de un factor (Paramétrica)**")
            else:
                st.success("✅ **Kruskal-Wallis (No paramétrica)**")
        else:
            st.info("ℹ️ Para más de dos grupos relacionados, normalmente se usa ANOVA para medidas repetidas o Friedman (no incluida en tu tabla).")

# -------------------------------------------------------
# CORRELACIÓN
# -------------------------------------------------------
elif objetivo == "Correlación entre variables":
    st.subheader("2️⃣ Normalidad en los datos")
    normalidad = st.selectbox("¿Tus variables son normales?", ["Sí", "No"])

    st.subheader("📌 Resultado:")
    if normalidad == "Sí":
        st.success("✅ **Correlación de Pearson (Paramétrica)**")
    else:
        st.success("✅ **Correlación de Spearman (No paramétrica)**")

# -------------------------------------------------------
# REGRESIÓN
# -------------------------------------------------------
elif objetivo == "Predicción (regresión)":
    st.subheader("📌 Resultado:")
    st.success("✅ **Regresión Lineal Simple (Paramétrica)**")
    st.write("Se usa cuando quieres predecir una variable Y usando una variable X.")

st.write("---")
st.write("👨‍🏫 *Dashboard generado automáticamente con base en el Ejercicio 1.*")
