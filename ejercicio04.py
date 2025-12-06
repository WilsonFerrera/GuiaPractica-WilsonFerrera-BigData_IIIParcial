import pandas as pd
import numpy as np

def to_numeric_clean(series):
    # Intentar convertir, manejando comas y espacios. Reemplaza no-numéricos por NaN.
    return pd.to_numeric(series.astype(str).str.replace(',','').str.strip(), errors='coerce')

def main():
    df = pd.read_csv("ventas.csv", encoding="utf-8")

    # Convertir campos esperados a numéricos
    for col in ["Cantidad","PrecioUnitario","Total"]:
        if col in df.columns:
            df[col + "_orig"] = df[col]
            df[col] = to_numeric_clean(df[col])

    # Calcular promedios ignorando NaN
    promedios = {}
    for col in ["Cantidad","PrecioUnitario","Total"]:
        if col in df.columns:
            mean = df[col].mean(skipna=True)
            promedios[col] = mean
            df[col] = df[col].fillna(mean)

    print("Promedios utilizados para reemplazo:", promedios)
    print("\nPrimeras filas tras corrección:")
    print(df[["Cantidad","PrecioUnitario","Total"]].head(6))

    df.to_csv("ventas_tipos_corregidos_ej04.csv", index=False, encoding="utf-8")
    print("Guardado en 'ventas_tipos_corregidos_ej04.csv'")

if __name__ == "__main__":
    main()
