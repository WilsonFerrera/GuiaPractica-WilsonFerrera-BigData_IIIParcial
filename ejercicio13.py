import pandas as pd

def main():
    df = pd.read_csv("ventas.csv", encoding="utf-8")
    if "Total" not in df.columns:
        df["Total"] = pd.to_numeric(df["Cantidad"], errors='coerce') * pd.to_numeric(df["PrecioUnitario"], errors='coerce')

    # Normalizar texto para agrupar consistentemente
    df["Cliente"] = df["Cliente"].astype(str).str.strip().str.title()
    df["Producto"] = df["Producto"].astype(str).str.strip().str.title()

    resumen = df.groupby(["Cliente","Producto"])["Total"].sum().reset_index()
    resumen = resumen.sort_values(["Cliente","Total"], ascending=[True,False])
    print("Primeras filas del resumen multinivel (Cliente-Producto):")
    print(resumen.head(20))

    resumen.to_csv("resumen_cliente_producto_ej13.csv", index=False, encoding="utf-8")
    print("Guardado en 'resumen_cliente_producto_ej13.csv'")

if __name__ == "__main__":
    main()
