import pandas as pd
import matplotlib.pyplot as plt
import os

# ==========================
# CONFIGURACIÓN
# ==========================

archivo = r"C:\Users\HP\Desktop\Proyecto final\proyecto final 2.0 densidad bosque-table.csv"

os.makedirs("resultados_densidad", exist_ok=True)

# ==========================
# LEER DATOS
# ==========================

df = pd.read_csv(archivo, skiprows=6, low_memory=False)

col_run = "[run number]"
col_step = "[step]"
col_densidad = "densidad-bosque"

col_sanos = 'count patches with [estado-arbol = "sano"]'
col_infestados = 'count patches with [estado-arbol = "infestado"]'
col_muertos = 'count patches with [estado-arbol = "muerto"]'

# Convertir a numérico
for col in [col_step, col_densidad, col_sanos, col_infestados, col_muertos]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# ==========================
# ÁRBOLES INICIALES POR CORRIDA
# ==========================

df_inicial = (
    df.sort_values(col_step)
      .groupby([col_run, col_densidad], as_index=False)
      .head(1)
      .copy()
)

df_inicial["arboles_iniciales"] = (
    df_inicial[col_sanos] +
    df_inicial[col_infestados] +
    df_inicial[col_muertos]
)

# ==========================
# ÁRBOLES MUERTOS FINALES POR CORRIDA
# ==========================

df_final = (
    df.sort_values(col_step)
      .groupby([col_run, col_densidad], as_index=False)
      .tail(1)
      .copy()
)

df_final["muertos_finales"] = df_final[col_muertos]

# ==========================
# UNIR DATOS
# ==========================

datos = pd.merge(
    df_final[[col_run, col_densidad, "muertos_finales"]],
    df_inicial[[col_run, col_densidad, "arboles_iniciales"]],
    on=[col_run, col_densidad]
)

datos["porcentaje_bosque_perdido"] = (
    datos["muertos_finales"] /
    datos["arboles_iniciales"]
) * 100

# ==========================
# RESUMEN POR DENSIDAD
# ==========================

resumen = (
    datos.groupby(col_densidad)["porcentaje_bosque_perdido"]
    .agg(["mean", "std"])
    .reset_index()
)

print(resumen)

resumen.to_csv(
    "resultados_densidad/resumen_porcentaje_bosque_perdido.csv",
    index=False
)

# ==========================
# GRÁFICA
# ==========================

plt.figure(figsize=(8, 5))

plt.plot(
    resumen[col_densidad],
    resumen["mean"],
    marker="o",
    linewidth=2
)

plt.xlabel("Densidad del bosque")
plt.ylabel("Bosque perdido (%)")
plt.title("Porcentaje de bosque perdido según la densidad")
plt.grid(True)

plt.tight_layout()

plt.savefig(
    "resultados_densidad/porcentaje_bosque_perdido_vs_densidad.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Gráfica guardada en resultados_densidad/")