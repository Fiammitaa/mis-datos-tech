import streamlit as st
import pandas as pd
import plotly.express as px

# Configuración estética
st.set_page_config(page_title="Data Mujeres Tech LATAM", layout="wide")

# Título con estilo
st.title("👩‍💻 Graduadas en Informática: Argentina, Brasil, Chile y Perú")
st.markdown("Visualización interactiva basada en registros históricos (2000-2024).")

# Carga de datos
@st.cache_data # Esto hace que la web cargue mucho más rápido
def load_data():
    # Nota: Asegúrate de que el CSV esté en la misma carpeta que este script
    df = pd.read_csv('graduadas_tech.csv')
    return df

try:
    df = load_data()

    # --- SIDEBAR: Filtros ---
    st.sidebar.header("Opciones de Visualización")
    paises = st.sidebar.multiselect(
        "Selecciona países:",
        options=df['Pais'].unique(),
        default=df['Pais'].unique()
    )

    rango_anios = st.sidebar.slider(
        "Rango de años:",
        int(df['Anio'].min()), int(df['Anio'].max()), 
        (2010, 2024)
    )

    # Aplicar filtros
    mask = (df['Pais'].isin(paises)) & (df['Anio'].between(rango_anios[0], rango_anios[1]))
    df_filtrado = df[mask]

    # --- GRÁFICO ---
    col1, col2 = st.columns([3, 1])

    with col1:
        fig = px.line(
            df_filtrado, 
            x="Anio", 
            y="Graduadas", 
            color="Pais",
            title="Crecimiento de Egresadas por Año",
            markers=True,
            template="plotly_dark" # O "plotly_white" según tu preferencia
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("Datos Totales")
        total_periodo = df_filtrado.groupby('Pais')['Graduadas'].sum().reset_index()
        st.dataframe(total_periodo, hide_index=True)

    # Botón para descargar el CSV filtrado
    csv = df_filtrado.to_csv(index=False).encode('utf-8')
    st.download_button("📥 Descargar datos filtrados (CSV)", csv, "datos_filtrados.csv", "text/csv")

except FileNotFoundError:
    st.error("⚠️ No se encontró el archivo 'graduadas_tech.csv'. Asegúrate de subirlo a tu repositorio.")