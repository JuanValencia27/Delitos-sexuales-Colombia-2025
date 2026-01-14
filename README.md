# 📊 Delitos Sexuales en Colombia – 2025

Proyecto de **análisis exploratorio de datos (EDA)** sobre los delitos sexuales registrados en Colombia durante el año 2025, utilizando datos oficiales y herramientas de análisis en Python.

---

## 🎯 Objetivo del proyecto

Analizar y comprender el comportamiento de los delitos sexuales en Colombia durante 2025, identificando:

* Patrones de ocurrencia
* Distribución por género
* Tipologías de delito más frecuentes
* Evolución temporal de los casos

El enfoque del proyecto es **descriptivo y analítico**, no predictivo, con énfasis en rigor metodológico y visualización clara de resultados.

---

## 🗂️ Estructura del proyecto

```
Delitos Sexuales Colombia 2025/
│
├── data/
│   ├── raw/                        # Dataset original (Excel)
│   │   └── Delitos_sexuales.xlsx
│   │
│   ├── processed/                  # Dataset limpio para análisis
│   │   └── Delitos_sexuales_limpio.csv
│   │
│   └── quality_reports/            # Reportes de calidad de datos
│       └── data_quality_report.txt
│
├── notebooks/
│   └── eda_delitos_sexuales_2025.ipynb  # Análisis exploratorio (EDA)
│
├── src/
│   ├── data_cleaning.py            # Limpieza y transformación de datos
│   └── data_quality.py             # Validación de calidad del dataset
│
├── README.md                       # Documentación del proyecto
└── requirements.txt                # Dependencias del proyecto
```

## Metodología

### 1. Limpieza de datos
- Eliminación de encabezados irrelevantes
- Selección del rango válido de observaciones
- Normalización de columnas
- Exportación a CSV con codificación UTF-8 

### 2. Validación de calidad
Se evaluaron las siguientes dimensiones:
- **Completitud** (valores nulos)
- **Duplicados**
- **Consistencia básica** (valores únicos esperados)
- **Validez numérica** (campos como código DANE y cantidad)

El reporte de calidad se genera automáticamente y se guarda en la carpeta `quality_reports/`.

### 3. Análisis Exploratorio de Datos (EDA)

Se desarrolló un EDA en Jupyter Notebook que incluye:

- Distribución general de delitos
- Tipos de delitos más frecuentes
- Cruce **tipo de delito × género**
- Análisis temporal mensual (serie de tiempo)
- Visualizaciones optimizadas para interpretación clara

---

## Principales hallazgos

- Los delitos sexuales presentan una **alta concentración en tipologías específicas**, principalmente relacionadas con acceso carnal y actos sexuales.
- Existe una **marcada asimetría por género**, con predominio de víctimas de género femenino, aunque la proporción varía según el tipo de delito.
- El análisis temporal muestra **variaciones mensuales relevantes**, con presencia de picos que sugieren posibles factores estacionales o contextuales.
- La mayoría de registros corresponden a eventos individuales (cantidad = 1), lo que confirma la granularidad del dataset.

> Este análisis es descriptivo y no establece relaciones causales.

---

## Consideraciones éticas

- El proyecto analiza **patrones de victimización**, no comportamientos individuales.
- No busca estigmatizar poblaciones ni emitir juicios de valor.
- El uso de los datos es estrictamente académico y analítico.

---

## Tecnologías utilizadas

- Python
- Pandas
- Matplotlib
- Jupyter Notebook

---

## Autor

- Juan José Cardeño Valencia
- Proyecto desarrollado con fines académicos y de aprendizaje en análisis de datos.


