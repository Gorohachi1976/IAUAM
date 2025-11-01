# Enriquecedor de Metadatos Musicales — MVP (Streamlit)

## Requisitos
- Python 3.10+
- pip

## Instalación
```bash
pip install -r requirements.txt
```

## Ejecución
```bash
streamlit run app.py
```
Abre el link local que muestra la terminal.

## Entrada esperada
Un CSV/Excel con columnas:
- `titulo`
- `interprete`
- `autor` (opcional)

## Salida
Un Excel `resultado_enriquecido.xlsx` con dos hojas:
- `resultado`: datos originales + columna `autor` (completada/inferida).
- `logs`: método de decisión y puntajes.

## Catálogo de referencia
Archivo `data/reference_catalog.csv` con columnas:
- `title`, `artist`, `author`, `iswc`, `publisher`

> En producción: reemplaza/expande este catálogo con tus fuentes confiables.
