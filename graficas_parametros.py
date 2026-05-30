import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("resultados_parametros", exist_ok=True)

archivos = {
    "alpha-levy": r"C:\Users\HP\Desktop\Proyecto final\proyecto final 2.0 alpha-levy-table.csv",
    "radio-atraccion": r"C:\Users\HP\Desktop\Proyecto final\proyecto final 2.0 radio-atraccion-table.csv",
    "generaciones-por-anio": r"C:\Users\HP\Desktop\Proyecto final\proyecto final 2.0 generaciones por año-table.csv",
    "tiempo-vuelo": r"C:\Users\HP\Desktop\Proyecto final\proyecto final 2.0 tiempo-vuelo-table.csv",
    "umbral-infestacion": r"C:\Users\HP\Desktop\Proyecto final\proyecto final 2.0 umbral-infesta-table.csv"
}

for parametro, archivo in archivos.items():

    print(f"\nProcesando {parametro}")

    df = pd.read_csv(archivo, skiprows=6, low_memory=False)

    col_run = "[run number]"
    col_step = "[step]"
    col_muertos = 'count patches with [estado-arbol = "muerto"]'

    df[parametro] = pd.to_numeric(df[parametro], errors="coerce")
    df[col_step] = pd.to_numeric(df[col_step], errors="coerce")
    df[col_muertos] = pd.to_numeric(df[col_muertos], errors="coerce")

    df_final = (
        df.sort_values(col_step)
          .groupby([col_run, parametro], as_index=False)
          .tail(1)
    )

    resumen = (
        df_final
        .groupby(parametro)[col_muertos]
        .agg(["mean"])
        .reset_index()
    )

    print(resumen)

    resumen.to_csv(
        f"resultados_parametros/resumen_{parametro}.csv",
        index=False
    )

    # ESTA PARTE DEBE IR DENTRO DEL FOR
    plt.figure(figsize=(8, 5))

    plt.plot(
        resumen[parametro],
        resumen["mean"],
        marker="o",
        linewidth=2
    )

    plt.xlabel(parametro)
    plt.ylabel("Árboles muertos promedio")
    plt.title(f"Efecto de {parametro}")
    plt.grid(True)

    plt.tight_layout()

    plt.savefig(
        f"resultados_parametros/{parametro}.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()

print("\nListo. Se guardaron las 5 gráficas en resultados_parametros.")