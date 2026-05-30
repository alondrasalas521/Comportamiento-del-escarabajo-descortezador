import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

# ==================================================
# CONFIGURACIÓN
# ==================================================

archivo = r"C:\Users\HP\Desktop\Proyecto final\proyecto final 2.0 tasarep_vs_umbral-table.csv"

# Crear carpeta de resultados
os.makedirs("resultados", exist_ok=True)

# ==================================================
# CARGAR DATOS
# ==================================================

print("Leyendo archivo...")

df = pd.read_csv(archivo, skiprows=6)

print("\nColumnas encontradas:")
for c in df.columns:
    print(c)

# ==================================================
# IDENTIFICAR COLUMNAS
# ==================================================

col_tasa = "tasa-reproduccion"
col_umbral = "umbral-infestacion"

# Buscar automáticamente la columna de muertos
col_muertos = None

for c in df.columns:
    if "muerto" in c.lower():
        col_muertos = c
        break

if col_muertos is None:
    raise Exception(
        "No encontré la columna de árboles muertos"
    )

print("\nColumna usada para muertos:")
print(col_muertos)

# Buscar columna step

col_step = None

for c in df.columns:
    if "step" in c.lower():
        col_step = c
        break

if col_step is None:
    raise Exception(
        "No encontré la columna [step]"
    )

# Buscar columna run

col_run = None

for c in df.columns:
    if "run number" in c.lower():
        col_run = c
        break

if col_run is None:
    raise Exception(
        "No encontré la columna [run number]"
    )

# ==================================================
# CONVERTIR A NUMÉRICO
# ==================================================

df[col_tasa] = pd.to_numeric(df[col_tasa])
df[col_umbral] = pd.to_numeric(df[col_umbral])
df[col_step] = pd.to_numeric(df[col_step])
df[col_muertos] = pd.to_numeric(df[col_muertos])

# ==================================================
# TOMAR ÚLTIMO TICK DE CADA CORRIDA
# ==================================================

df_final = (
    df.sort_values(col_step)
      .groupby(
          [col_run, col_tasa, col_umbral],
          as_index=False
      )
      .tail(1)
)

print("\nNúmero de corridas:")
print(len(df_final))

# ==================================================
# TABLA PROMEDIO
# ==================================================

tabla = df_final.pivot_table(
    values=col_muertos,
    index=col_tasa,
    columns=col_umbral,
    aggfunc=np.mean
)

print("\nTabla promedio:")
print(tabla)

tabla.to_csv(
    "resultados/tabla_promedios.csv"
)

# ==================================================
# HEATMAP
# ==================================================

plt.figure(figsize=(9,6))

im = plt.imshow(
    tabla.values,
    aspect="auto",
    origin="lower"
)

plt.colorbar(
    im,
    label="Árboles muertos promedio"
)

plt.xticks(
    range(len(tabla.columns)),
    tabla.columns
)

plt.yticks(
    range(len(tabla.index)),
    tabla.index
)

plt.xlabel("Umbral de infestación")
plt.ylabel("Tasa de reproducción")

plt.title(
    "Mortalidad final del bosque"
)

for i in range(tabla.shape[0]):
    for j in range(tabla.shape[1]):

        plt.text(
            j,
            i,
            f"{tabla.iloc[i,j]:.0f}",
            ha="center",
            va="center"
        )

plt.tight_layout()

plt.savefig(
    "resultados/heatmap_rep_vs_umbral.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ==================================================
# CURVAS MUERTOS VS UMBRAL
# ==================================================

plt.figure(figsize=(10,6))

for tasa in sorted(df_final[col_tasa].unique()):

    datos = (
        df_final[
            df_final[col_tasa] == tasa
        ]
        .groupby(col_umbral)[col_muertos]
        .mean()
    )

    plt.plot(
        datos.index,
        datos.values,
        marker="o",
        linewidth=2,
        label=f"{tasa}"
    )

plt.xlabel(
    "Umbral de infestación"
)

plt.ylabel(
    "Árboles muertos promedio"
)

plt.title(
    "Árboles muertos vs umbral"
)

plt.grid(True)

plt.legend(
    title="Tasa reproducción",
    bbox_to_anchor=(1.05,1),
    loc="upper left"
)

plt.tight_layout()

plt.savefig(
    "resultados/curvas_muertos_vs_umbral.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ==================================================
# BARRAS DE ERROR
# ==================================================

plt.figure(figsize=(10,6))

for tasa in sorted(df_final[col_tasa].unique()):

    grupo = df_final[
        df_final[col_tasa] == tasa
    ]

    medias = (
        grupo.groupby(col_umbral)
        [col_muertos]
        .mean()
    )

    desv = (
        grupo.groupby(col_umbral)
        [col_muertos]
        .std()
    )

    plt.errorbar(
        medias.index,
        medias.values,
        yerr=desv.values,
        marker="o",
        capsize=4,
        linewidth=2,
        label=f"{tasa}"
    )

plt.xlabel(
    "Umbral de infestación"
)

plt.ylabel(
    "Árboles muertos promedio"
)

plt.title(
    "Mortalidad promedio ± desviación estándar"
)

plt.grid(True)

plt.legend(
    title="Tasa reproducción",
    bbox_to_anchor=(1.05,1),
    loc="upper left"
)

plt.tight_layout()

plt.savefig(
    "resultados/errorbars_muertos_vs_umbral.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\n===================================")
print("ANÁLISIS TERMINADO")
print("===================================")
print("Archivos guardados en:")
print("resultados/")
print()
print("- tabla_promedios.csv")
print("- heatmap_rep_vs_umbral.png")
print("- curvas_muertos_vs_umbral.png")
print("- errorbars_muertos_vs_umbral.png")