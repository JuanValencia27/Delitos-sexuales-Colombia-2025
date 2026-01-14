import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_RAW = BASE_DIR / "data" / "raw"
DATA_PROCESSED = BASE_DIR / "data" / "processed"

# Crear carpetas si no existen
DATA_PROCESSED.mkdir(parents=True, exist_ok=True)


def limpiar_datos():
    input_file = DATA_RAW / "Delitos_sexuales.xlsx"
    output_file = DATA_PROCESSED / "Delitos_sexuales_limpio.csv"

    # 1. Leer Excel desde la fila correcta
    df_raw = pd.read_excel(
        input_file,
        header=10,          # Fila 11
        nrows=31465 - 10,
        dtype=str
    )

    # 2. Eliminar columnas basura
    df = df_raw.loc[:, ~df_raw.columns.str.contains("^Unnamed")]

    # 3. Eliminar filas completamente vacías
    df = df.dropna(how="all")

    # 4. Normalizar nombres de columnas
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace(r"[^\w]", "", regex=True)
    )

    # 5. Eliminar filas de totales
    for col in df.columns:
        df = df[~df[col].astype(str).str.contains("total", case=False, na=False)]

    # 6. Procesar fecha (CLAVE)
    df["fecha_hecho"] = pd.to_datetime(
        df["fecha_hecho"],
        format="%d/%m/%Y",
        errors="coerce"
    )

    # 7. Crear columnas temporales limpias
    df["mes"] = df["fecha_hecho"].dt.month
    df["anio"] = df["fecha_hecho"].dt.year
    df["mes_anio"] = df["fecha_hecho"].dt.to_period("M").astype(str)

    # 8. Resetear índice
    df = df.reset_index(drop=True)

    # 9. Exportar CSV
    df.to_csv(
        output_file,
        index=False,
        encoding="utf-8-sig"
    )

    print("Datos limpios exportados correctamente con columnas temporales.")


if __name__ == "__main__":
    limpiar_datos()
