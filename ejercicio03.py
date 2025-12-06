import pandas as pd

def aplicar_descuento(total):
    # Regla ejemplo: >=200 ->10%, >=100 ->5%, else 0
    try:
        t = float(total)
    except:
        return 0.0
    if t >= 200:
        return 0.10
    if t >= 100:
        return 0.05
    return 0.0

def main():
    df = pd.read_csv("ventas.csv", encoding="utf-8")
    # Asegurar que exista Total
    if "Total" not in df.columns:
        df["Total"] = pd.to_numeric(df["Cantidad"], errors='coerce') * pd.to_numeric(df["PrecioUnitario"], errors='coerce')

    df["Descuento"] = df["Total"].apply(aplicar_descuento)
    df["Total_con_descuento"] = df["Total"] * (1 - df["Descuento"])

    print("Primeras filas con descuento calculado:")
    print(df[["Fecha","Cliente","Producto","Total","Descuento","Total_con_descuento"]].head(8))
    df.to_csv("ventas_con_descuento_ej03.csv", index=False, encoding="utf-8")
    print("Guardado en 'ventas_con_descuento_ej03.csv'")

if __name__ == "__main__":
    main()
