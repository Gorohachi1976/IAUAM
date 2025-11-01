import streamlit as st
import pandas as pd
from core.reference import ReferenceCatalog
from core.inference import lookup_fuzzy, llm_author_guess
from core.export import export_with_logs

st.set_page_config(page_title="Metadatos Musicales (MVP)", layout="wide")
st.title("🔎 Enriquecedor de Metadatos Musicales — MVP")

st.sidebar.header("1) Subir archivo")
up = st.sidebar.file_uploader("Excel/CSV con columnas: titulo, interprete, [autor opcional]", type=["xlsx", "xls", "csv"]) 

st.sidebar.header("2) Parámetros")
thr = st.sidebar.slider("Umbral fuzzy (0-100)", 80, 99, 92)
usar_llm = st.sidebar.checkbox("Usar LLM (simulado)", value=True)

if up:
    if up.name.endswith(".csv"):
        df = pd.read_csv(up)
    else:
        df = pd.read_excel(up)

    st.subheader("Vista previa")
    st.dataframe(df.head(20))

    cols = [c.lower() for c in df.columns]
    try:
        t_idx = cols.index("titulo")
        a_idx = cols.index("interprete")
    except ValueError:
        st.error("El archivo debe contener columnas 'titulo' y 'interprete'.")
        st.stop()

    ref = ReferenceCatalog()
    st.info("Catálogo de referencia cargado: {} filas".format(len(ref.df)))

    if st.button("Procesar archivo"):
        progress = st.progress(0)
        results = []
        total = len(df)
        for i, row in df.iterrows():
            title = str(row.iloc[t_idx])
            artist = str(row.iloc[a_idx])

            r = ref.lookup_exact(title, artist)

            if r is None:
                r = lookup_fuzzy(title, artist, ref.df, threshold=thr)

            if r is None and usar_llm:
                r = llm_author_guess(title, artist)

            results.append(r)
            progress.progress(int(((i+1)/total)*100))

        path = export_with_logs(df, results)
        st.success("¡Listo! Archivo enriquecido generado.")
        with open(path, "rb") as f:
            st.download_button(
                label="⬇️ Descargar resultado_enriquecido.xlsx",
                data=f,
                file_name="resultado_enriquecido.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            )
else:
    st.info("Sube un archivo para comenzar.")

st.caption("MVP educativo. Para uso productivo: agregar autenticación, BD, colas y auditoría.")
