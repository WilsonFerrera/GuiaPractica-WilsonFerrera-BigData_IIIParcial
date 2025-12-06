import pandas as pd

def main():
    df = pd.read_csv("ventas.csv", encoding="utf-8")
    if "Total" not in df.columns:
        df["Total"] = pd.to_numeric(df["Cantidad"], errors='coerce') * pd.to_numeric(df["PrecioUnitario"], errors='coerce')

    # Filtrar registros con Total mayor que un umbral (ejemplo: >100)
    umbral = 100
    df_filtrado = df[pd.to_numeric(df["Total"], errors='coerce') > umbral]

    df_ordenado = df_filtrado.sort_values(by="Total", ascending=False)
    print(f"Registros con Total > {umbral}: {len(df_ordenado)}")
    print(df_ordenado[["Fecha","Cliente","Producto","Total"]].head(10))

    df_ordenado.to_csv("ventas_filtradas_ordenadas_ej06.csv", index=False, encoding="utf-8")
    print("Guardado en 'ventas_filtradas_ordenadas_ej06.csv'")

if __name__ == "__main__":
    main()
