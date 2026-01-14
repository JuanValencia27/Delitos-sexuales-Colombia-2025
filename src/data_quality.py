import pandas as pd
from pathlib import Path

# =========================
# RUTAS DEL PROYECTO
# =========================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PROCESSED = BASE_DIR / "data" / "processed"
QUALITY_REPORTS = BASE_DIR / "data" / "quality_reports"

QUALITY_REPORTS.mkdir(parents=True, exist_ok=True)


# =========================
# FUNCIÓN PRINCIPAL
# =========================

def validar_calidad():
    input_file = DATA_PROCESSED / "Delitos_sexuales_limpio.csv"
    report_file = QUALITY_REPORTS / "data_quality_report.txt"

    if not input_file.exists():
        raise FileNotFoundError(f"No se encontró el archivo: {input_file}")

    df = pd.read_csv(input_file, encoding="utf-8-sig")

    with open(report_file, "w", encoding="utf-8") as report:
        report.write("REPORTE DE CALIDAD DE DATOS\n")
        report.write("Delitos Sexuales Colombia 2025\n")
        report.write("=" * 50 + "\n\n")

        # -------------------------
        # 1. Dimensiones del dataset
        # -------------------------
        report.write("1. DIMENSIONES DEL DATASET\n")
        report.write(f"Filas: {df.shape[0]}\n")
        report.write(f"Columnas: {df.shape[1]}\n\n")

        # -------------------------
        # 2. Valores nulos
        # -------------------------
        report.write("2. COMPLETITUD (VALORES NULOS)\n")
        nulls = df.isna().sum()
        null_pct = (df.isna().mean() * 100).round(2)

        for col in df.columns:
            report.write(
                f"{col}: {nulls[col]} nulos ({null_pct[col]}%)\n"
            )
        report.write("\n")

        # -------------------------
        # 3. Duplicados
        # -------------------------
        report.write("3. DUPLICADOS\n")
        total_duplicates = df.duplicated().sum()
        report.write(f"Filas duplicadas totales: {total_duplicates}\n\n")

        # -------------------------
        # 4. Consistencia básica (texto)
        # -------------------------
        report.write("4. CONSISTENCIA BÁSICA\n")
        text_columns = df.select_dtypes(include="object").columns

        for col in text_columns:
            unique_count = df[col].nunique(dropna=True)
            report.write(f"{col}: {unique_count} valores únicos\n")

        report.write("\n")

        # -------------------------
        # 5. Validez numérica
        # -------------------------
        report.write("5. VALIDEZ NUMÉRICA\n")
        numeric_cols = df.select_dtypes(include="number").columns

        if numeric_cols.empty:
            report.write("No se detectaron columnas numéricas.\n")
        else:
            for col in numeric_cols:
                report.write(f"\nColumna: {col}\n")
                report.write(str(df[col].describe()) + "\n")

        report.write("\n")

        # -------------------------
        # 6. VALIDACIONES TEMPORALES
        # -------------------------
        report.write("6. VALIDACIONES TEMPORALES\n")

        # Fecha válida
        if "fecha_hecho" in df.columns:
            fechas_invalidas = df["fecha_hecho"].isna().sum()
            report.write(f"Fechas inválidas (NaT): {fechas_invalidas}\n")

            anios = df["anio"].dropna().unique()
            report.write(f"Años detectados: {sorted(anios)}\n")

        # Mes válido
        if "mes" in df.columns:
            meses_invalidos = df[
                (df["mes"].isna()) | (df["mes"] < 1) | (df["mes"] > 12)
            ].shape[0]

            report.write(
                f"Registros con mes inválido: {meses_invalidos}\n"
            )

        # Mes-Año consistente
        if {"mes", "anio", "mes_anio"}.issubset(df.columns):
            inconsistencias = df[
                df["mes_anio"] != (
                    df["anio"].astype(str) + "-" +
                    df["mes"].astype(int).astype(str).str.zfill(2)
                )
            ].shape[0]

            report.write(
                f"Inconsistencias mes / año / mes_anio: {inconsistencias}\n"
            )

        report.write("\n")



        report.write("FIN DEL REPORTE\n")

    print("✔ Reporte de calidad generado correctamente.")


# =========================
# EJECUCIÓN DIRECTA
# =========================

if __name__ == "__main__":
    validar_calidad()
